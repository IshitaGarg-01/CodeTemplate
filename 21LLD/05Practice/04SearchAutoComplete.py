"""
Seach auto complete runs on trie data structure to quickly find the most likely words with a given prefix.

Primary Requirements:
    - Given a prefix, return the most likely k words with that prefix.
    - Incremental typing support.
    - Support sentences as well as single words.
    - Update the query completed for future
    - Handle concurrent operations.
    - Extend for ranking
    - Should be able to handle with low latency.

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
"""

from collections import defaultdict
import heapq

class TrieNode:
    def __init__(self):
        self._children = {} # children map <char, node>
        self._is_end = False
        self._top_k = [] # minheap of topk element
        self._sentences = set()

    def get_children(self):
        return self._children

    def add_children(self, ch, node):
        self._children[ch] = node

    def get_child_node(self, ch):
        if ch not in self._children:
            return None
        return self._children[ch]

    def append_sentences(self, sentence):
        self._sentences.add(sentence)

    def get_sentences(self):
        return self._sentences

    def set_is_end(self):
        self._is_end = True

    def get_topk(self):
        return self._top_k

    def set_topk(self, heap):
        self._top_k = heap


class AutocompleteSystem:
    TOP_K = 3
    def __init__(self, sentences, times):
        self.root = TrieNode()
        self.current_input = ""
        self.sentence_freq = defaultdict(int)

        # Build initial trie
        for sentence, freq in zip(sentences, times):
            self._add_sentence(sentence=sentence, ct=freq)

    def input(self, c):
        if c == '#':
            self._add_sentence()
            self.current_input = ""
            return []
        self.current_input +=c
        return self._get_suggestions()

    def _add_sentence(self, sentence=None, ct=1):
        if sentence is not None:
            self.current_input = sentence
        self.sentence_freq[self.current_input] += ct
        curr = self.root
        for c in self.current_input:
            if c not in curr.get_children():
                node = TrieNode()
                curr.add_children(c, node)

            curr = curr.get_child_node(c)

            curr.append_sentences(self.current_input)

            self._update_topk(curr)

        curr.set_is_end()
        self.current_input = ""

    def _get_suggestions(self):
        curr = self.root
        for c in self.current_input:
            if c not in curr.get_children():
                return []

            curr = curr.get_child_node(c)

        topk = curr.get_topk()
        topk.sort(key=lambda x: (-x[0], x[1]))
        return [word for _,word in topk]


    def _update_topk(self, node):
        heap = []

        for sentence in node.get_sentences():
            freq = self.sentence_freq[sentence]

            heapq.heappush(heap, (freq, sentence))

            if len(heap) > self.TOP_K:
                heapq.heappop(heap)

        node.set_topk(heap)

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