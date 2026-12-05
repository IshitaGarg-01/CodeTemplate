"""

LRU is a cache replacement policy that is used to store the most recently used items in the cache.

primary requirements:
    - Users should be able to get and put items to the cache. with a predefined capacity.
    - Cache should automaically evict the least recently used items.
    - Cache should be O(1) for both get and put operations.
Error handling:
    - If get is called on a key that is not in the cache, return None.
    - If put is called on a key that is already in the cache, update the value of the key.
Scope boundries:
    - Cache should be able to handle generic key-value pairs.
    - Cache should be able to handle concurrent operations.

If we want to have O(1), we need to think of a data structure that supports fast insertion and deletion at any index.
Arrays, vectors, set, map, stack? (won't work) for deleting at any index.
Linked List? (will work) for deleting at any index. as long as i know the node address.
better to have a doubly linked list, because we need to know the previous node to delete it.
We can use a hashmap to store the key-node pairs, to get the node address in O(1) time.

Class Design:
    - Node:
        - key: key of the item
        - value: value of the item
        - prev: previous node in the linked list
        - next: next node in the linked list
    - DoublyLinkedList:
        - head: head of the linked list
        - tail: tail of the linked list
        - append(node): append a node to the end of the linked list
        - remove(node): remove a node from the linked list
        - move_to_end(node): move a node to the end of the linked list
    - LRUCache:
        - capacity: capacity of the cache
        - cache: dictionary of key-node pairs
        - dll: doubly linked list of nodes
        - get(key): get the value of the key if it exists in the cache, otherwise return None.
        - put(key, value): update the value of the key if it exists in the cache, otherwise add the key-value pair to the cache.
"""

from curses import KEY_UNDO
import threading
import random

class Node:
    def __init__(self, key, value):
        self._key = key
        self._value = value
        self._prev = None
        self._next = None

    def get_key(self):
        return self._key

    def get_value(self):
        return self._value

    def set_value(self, value):
        self._value = value

    def get_prev(self):
        return self._prev

    def get_next(self):
        return self._next

    def set_prev(self, prev):
        self._prev = prev

    def set_next(self, next):
        self._next = next

class DoublyLinkedList:
    def __init__(self):
        self._head = None
        self._tail = None

    def get_head(self):
        return self._head

    def get_tail(self):
        return self._tail

    def append(self, node):
        if node is None:
            return
        if self._head is None:
            self._head = node
            self._tail = node
        else:
            self._tail.set_next(node)
            node.set_prev(self._tail)
            self._tail = node

    def soft_remove(self, node):
        if node is None:
            return
        if node.get_prev() is not None:
            node.get_prev().set_next(node.get_next())
        if node.get_next() is not None:
            node.get_next().set_prev(node.get_prev())
        if node == self._head:
            self._head = node.get_next()
        if node == self._tail:
            self._tail = node.get_prev()
        node.set_prev(None)
        node.set_next(None)

    def move_to_end(self, node):
        if node is None:
            return
        self.soft_remove(node)
        self.append(node)

    def remove(self, node):
        if node is None:
            return
        self.soft_remove(node)
        del node

    def evict(self):
        if self._head is None:
            return
        node = self._head
        key = node.get_key()
        self.soft_remove(node)
        del node
        return key

class LRUCache:
    def __init__(self, capacity):
        self._capacity = capacity
        self._cache = {}
        self._dll = DoublyLinkedList()
        self._lock = threading.Lock()

    def put(self, key, value):
        with self._lock:
            if key in self._cache:
                node = self._cache[key]
                node.set_value(value)
                self._dll.move_to_end(node)
            else:
                node = Node(key, value)
                self._cache[key] = node
                self._dll.append(node)
                if len(self._cache) > self._capacity:
                    evicted_key = self._dll.evict()
                    del self._cache[evicted_key]

    def get(self, key):
        if key not in self._cache:
            return None
        with self._lock:
            node = self._cache[key]
            self._dll.move_to_end(node)
            return node.get_value()

    def get_cache_size(self):
        with self._lock:
            return len(self._cache)

    def get_cache_capacity(self):
        return self._capacity

def test_demo():
    print("=== LRU Cache Demo ===\n")

    cache = LRUCache(3)

    # Test 1: Basic put and get
    print("1. Adding items to cache (capacity = 3)")
    cache.put("a", 1)
    print("   put('a', 1)")
    cache.put("b", 2)
    print("   put('b', 2)")
    cache.put("c", 3)
    print("   put('c', 3)")
    print("   Cache state: {a=1, b=2, c=3}")

    # Test 2: Get operation updates recency
    print("\n2. Accessing 'a' makes it most recently used")
    value_a = cache.get("a")
    print(f"   get('a') = {value_a}")
    print("   Order now: b (LRU) -> c -> a (MRU)")

    # Test 3: Eviction on capacity overflow
    print("\n3. Adding 'd' should evict 'b' (the LRU item)")
    cache.put("d", 4)
    print("   put('d', 4)")

    value_b = cache.get("b")
    print(f"   get('b') = {value_b} (None means evicted)")

    # Test 4: Verify other items still exist
    print("\n4. Verifying other items still accessible")
    print(f"   get('c') = {cache.get('c')}")
    print(f"   get('a') = {cache.get('a')}")
    print(f"   get('d') = {cache.get('d')}")

    # Test 5: Update existing key
    print("\n5. Updating existing key")
    cache.put("c", 30)
    print("   put('c', 30) - updates value and marks as MRU")
    print(f"   get('c') = {cache.get('c')}")

    # Test 6: Add another item, should evict 'a' now
    print("\n6. Adding 'e' should evict 'a' (now the LRU)")
    cache.put("e", 5)
    print("   put('e', 5)")
    print(f"   get('a') = {cache.get('a')} (None means evicted)")
    print(f"   get('d') = {cache.get('d')}")

    print("\n=== Demo Complete ===")

def test_multithreading():
    print("=== Multithreading Test ===\n")
    cache = LRUCache(3)

    key_value_pairs = [("a", 1), ("b", 2), ("c", 3), ("d", 4), ("e", 5)]

    def thread_simulator():
        for i in range(10):
            process = random.randint(0, 1)
            if process == 0:
                key, value = key_value_pairs[random.randint(0, len(key_value_pairs) - 1)]
                cache.put(key, value)
            else:
                key = key_value_pairs[random.randint(0, len(key_value_pairs) - 1)][0]
                value = cache.get(key)
                if value is None:
                    print(f"   get('{key}') = None")
                else:
                    print(f"   get('{key}') = {value}")

            cache_size = cache.get_cache_size()
            cache_capacity = cache.get_cache_capacity()
            if cache_size > cache_capacity:
                raise Exception("Cache size is greater than capacity")

    threads = []
    for i in range(10):
        threads.append(
            threading.Thread(target=thread_simulator, daemon=True))
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    print("=== Multithreading Test Complete ===")

def main():
    test_demo()
    test_multithreading()

if __name__ == "__main__":
    main()
