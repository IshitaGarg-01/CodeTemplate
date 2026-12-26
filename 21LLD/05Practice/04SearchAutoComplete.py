"""
Seach auto complete runs on trie data structure to quickly find the most likely words with a given prefix.

Primary Requirements:
Support inserting words into an internal dictionary.
Return suggestions when a user types a prefix.
Suggestions should be ranked based on a configurable strategy (alphabetical or frequency-based).
The number of suggestions returned should be configurable.
Frequency count is incremented each time a word is added.
Words and prefixes are treated case-insensitively.

Class Design:
    - TrieNode:
        - children: dictionary of characters to trie
        - is_end: boolean
        - top_k: list of top k sentences with this prefix (cache for faster access)
        - sentences: set of sentences that pass through this node (for updating top_k when frequency changes)

    - AutocompleteSystem:
        - root: Trienode
        - input: string to keep track of current input
        - add_sentence(word): inserts a word into the trie when we receive a completed query using #
        - get_suggestions: returns topk suggestions for the given input
        - _update_topk(node): updates the top_k list for a given node


    Question-
    input: 
    Word list: all known search suggestions
    Top k: maximum number of suggestions
    Typed prefix: text entered by the user
    Optional frequency: ranking weight for each word
"""

from collections import defaultdict
import heapq

class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_word = False
        self.frequency = 0
        self.suggestions = []  # top words below this prefix


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str):
        node = self.root

        for char in word.lower():
            node = node.children.setdefault(char, TrieNode())

        node.is_word = True
        node.suggestions.append(word)

    def search(self, prefix: str):
        node = self.root

        for char in prefix.lower():
            if char not in node.children:
                return []
            node = node.children[char]

        return node.suggestions

    def record_frequency(self, word: str, increment: int = 1):
        node = self.root
        word = word.lower()

        for char in word:
            if char not in node.children:
                return
            node = node.children[char]

        if node.is_word:
            node.frequency += increment


class AutocompleteSystem:
    TOP_K = 3

    def __init__(self, sentences, times):
        self.trie = Trie()
        self.current_input = ""
        self.sentence_freq = defaultdict(int)
        self.prefix_sentences = defaultdict(set)

        for sentence, freq in zip(sentences, times):
            self._add_sentence(sentence=sentence, ct=freq)

    def input(self, c):
        if c == '#':
            self._add_sentence()
            self.current_input = ""
            return []

        self.current_input += c
        return self._get_suggestions()

    def _add_sentence(self, sentence=None, ct=1):
        sentence = sentence if sentence is not None else self.current_input
        sentence = sentence.lower()

        if not sentence:
            return

        self.trie.insert(sentence)
        self.sentence_freq[sentence] += ct

        for end in range(1, len(sentence) + 1):
            prefix = sentence[:end]
            self.prefix_sentences[prefix].add(sentence)
            self._update_topk(prefix)

    def _get_suggestions(self):
        prefix = self.current_input.lower()
        node = self.trie.root

        for c in prefix:
            if c not in node.children:
                return []
            node = node.children[c]

        topk = sorted(
            self.prefix_sentences[prefix],
            key=lambda word: (-self.sentence_freq[word], word)
        )[:self.TOP_K]

        return topk

    def _update_topk(self, prefix):
        # Prefix cache is refreshed after frequency changes.
        return sorted(
            self.prefix_sentences[prefix],
            key=lambda word: (-self.sentence_freq[word], word)
        )[:self.TOP_K]

def main():
    sentences = [
        "i love you",
        "island",
        "ironman",
        "i love leetcode"
    ]

    times = [5, 3, 2, 2]
    system = AutocompleteSystem(sentences, times)

    print(system.input('i'))
    # ["i love you", "island", "i love leetcode"]

    print(system.input(' '))
    # ["i love you", "i love leetcode"]

    print(system.input('a'))
    # []

    print(system.input('#'))
    # []

if __name__ == "__main__":
    main()