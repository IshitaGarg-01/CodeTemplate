"""
Bloom Filter is a probablistic data structure that is used to test whether an element is a member of a set.

Used generally in
- checking username exists?
- Malicious URL detection
- Avoiding one hit wonders in caching mechanisms

Primary Requirements:
- Will have a insert and lookup methods.
- Should handle strings as input.
- Must have false positive rate < 1%
- Expected to work with 1 million elements.
- Must be O(k) for both insert and lookup operations. where k is the number of hash functions.
- Must be able to handle concurrent operations.

Class Design:

BloomConfig:
    expected_num_elements: expected number of elements to be inserted into the bloom filter.
    expected_false_positive_rate: expected false positive rate.
    num_hash_functions: number of hash functions to use.
    bit_array_size: size of the bit array to use.

BloomFilter:
    bitarray: bit array to store the presence of the elements
    Hashing Strategy: A configurable strategy to hash the elements.
    BloomConfig: A configurable configuration for the bloom filter.
        - Expected Number of Elements
        - Expected False Positive Rate
    insert(element): insert an element into the bloom filter
    lookup(element): lookup an element in the bloom filter, return True if it is probably present, False otherwise.
    BloomFilterBuilder: A builder class to build the bloom filter.
        - with_bloom_config(bloom_config: BloomConfig): set the bloom config for the bloom filter.
        - with_hashing_strategy(hashing_strategy: HashingStrategy): set the hashing strategy for the bloom filter.
        - build(): build the bloom filter.

Hashing Strategy:
    - get_hash(element, seed, bit_array_size): get the hash of the element using the seed.
"""

from abc import ABC, abstractmethod
from fnvhash import fnv1a_32
import mmh3
import math
import threading

class BitArray:
    def __init__(self, size: int):
        self._size = size
        self._bit_array = [0] * size

    def set(self, index: int):
        self._bit_array[index] = 1

    def get(self, index: int):
        return self._bit_array[index]

    def reset(self):
        self._bit_array = [0] * self._size

class BloomConfig:
    def __init__(self, expected_num_elements: int, expected_false_positive_rate: float):
        self._expected_num_elements = expected_num_elements
        self._expected_false_positive_rate = expected_false_positive_rate
        self._num_hash_functions = 0
        self._bit_array_size = 0
        self._init_bloom_config()

    def _init_bloom_config(self):
        """
        m = number of bits in the bit array
        n = number of elements in the bloom filter
        k = number of hash functions
        p = false positive rate
        Important derivations:
        probablity of a bit being 0 with 1 hash function: (1 - 1/m)
        probablity of a bit being 0 with k hash functions: (1 - 1/m)^k
        probablity of a bit being 0 with n elements: (1 - 1/m)^(n*k)
        probablity of a bit being 1 with n elements: 1 - (1 - 1/m)^(n*k)
        probablity of all k bits being 1 for a incoming element: (1 - (1 - 1/m)^(n*k))^k

        now m -> inf, we can use euler's approximation [(1-1/m)^m -> e^-1] to get the value of (1 - 1/m)^(n*k) -> e^(-n*k/m)
        so probablity of all k bits being 1 for a incoming element [Probability of false positive]: (1- e^(-n*k/m))^k

        for optimal false positive rate, we need to minimize it.
        that gives

        k = m/n ln(2)

        p = (1- e^(-n*k/m))^k
        p = (1- e^(-n*m/n ln(2)/m))^(m/n ln(2))
        p = (1- e^(-ln(2)))^(m/n ln(2))
        p = 1/2 ^ (m/n ln(2))
        ln(p) = (m/n ln(2)) *  -ln(2)

        m = - n*ln(p)/ln(2)^2
        """

        self._bit_array_size = int(- self._expected_num_elements * math.log(self._expected_false_positive_rate) // (math.log(2) ** 2))
        self._num_hash_functions = int(self._bit_array_size / self._expected_num_elements * math.log(2))

    def get_bit_array_size(self):
        return self._bit_array_size

    def get_num_hash_functions(self):
        return self._num_hash_functions

class HashingStrategy(ABC):
    @abstractmethod
    def get_hash(self, element, seed: int, bit_array_size: int):
        pass

class MurmurHashStrategy(HashingStrategy):
    def get_hash(self, element, seed: int, bit_array_size: int):
        return mmh3.hash(element, seed) % bit_array_size

class FNVHashStrategy(HashingStrategy):
    def get_hash(self, element, seed: int, bit_array_size: int):
        return fnv1a_32(element, seed) % bit_array_size

class BloomFilter:
    def __init__(self):
        self._bit_array = None
        self._hashing_strategy = MurmurHashStrategy()
        self._bloom_config = None
        self._lock = threading.Lock()

    class BloomFilterBuilder:
        def __init__(self):
            self._bloom_filter = BloomFilter()

        def bloom_config(self, bloom_config: BloomConfig):
            self._bloom_filter._bloom_config = bloom_config
            return self

        def hashing_strategy(self, hashing_strategy: HashingStrategy):
            self._bloom_filter._hashing_strategy = hashing_strategy
            return self

        def build(self):
            if self._bloom_filter._bloom_config is None:
                raise ValueError("Bloom config is required")
            bit_array_size = self._bloom_filter._bloom_config.get_bit_array_size()
            if bit_array_size is None:
                raise ValueError("Bit array size is required")
            self._bloom_filter._bit_array = BitArray(bit_array_size)
            return self._bloom_filter

    def insert(self, element: str):
        if self._bit_array is None:
            raise ValueError("Bloom filter is not built")

        with self._lock:
            for i in range(self._bloom_config.get_num_hash_functions()):
                hash_value = self._hashing_strategy.get_hash(element, i, self._bloom_config.get_bit_array_size())
                self._bit_array.set(hash_value)

    def lookup(self, element: str):
        if self._bit_array is None:
            raise ValueError("Bloom filter is not built")

        with self._lock:
            for i in range(self._bloom_config.get_num_hash_functions()):
                hash_value = self._hashing_strategy.get_hash(element, i, self._bloom_config.get_bit_array_size())
                if self._bit_array.get(hash_value) == 0:
                    return False

            return True

def main():
    print("=== Bloom Filter Demo ===\n")

    print("1. Creating Bloom filter (expected: 1000, FP rate: 1%)")
    bf = BloomFilter.Builder(1000) \
        .false_positive_rate(0.01) \
        .build()
    config = bf.config
    print(f"   Bit array size: {config.bit_array_size}")
    print(f"   Hash functions: {config.num_hash_functions}")
    print("   Using default MurmurHashStrategy")

    bf.add("apple")
    bf.add("banana")
    bf.add("cherry")
    print("   Added: apple, banana, cherry")

    print("\n2. Checking membership")
    print(f"   might_contain('apple')  = {bf.might_contain('apple')}")
    print(f"   might_contain('banana') = {bf.might_contain('banana')}")
    print(f"   might_contain('cherry') = {bf.might_contain('cherry')}")
    print(f"   might_contain('grape')  = {bf.might_contain('grape')}")
    print(f"   might_contain('mango')  = {bf.might_contain('mango')}")

    print("\n3. Creating filter with FNV hash strategy")
    fnv_filter = BloomFilter.Builder(1000) \
        .false_positive_rate(0.01) \
        .hash_strategy(FNVHashStrategy()) \
        .build()

    fnv_filter.add("hello")
    fnv_filter.add("world")
    print("   Added: hello, world")
    print(f"   might_contain('hello') = {fnv_filter.might_contain('hello')}")
    print(f"   might_contain('world') = {fnv_filter.might_contain('world')}")
    print(f"   might_contain('foo')   = {fnv_filter.might_contain('foo')}")

    print("\n4. Testing clear()")
    bf.clear()
    print("   Cleared the filter")
    print(f"   might_contain('apple')  = {bf.might_contain('apple')}")
    print(f"   might_contain('banana') = {bf.might_contain('banana')}")

    print("\n5. False positive demonstration")
    small_filter = BloomFilter.Builder(10) \
        .false_positive_rate(0.1) \
        .build()
    small_filter.add("cat")
    small_filter.add("dog")
    small_filter.add("bird")
    print("   Small filter (expected: 10, FP rate: 10%)")
    print("   Added: cat, dog, bird")

    false_positives = 0
    test_words = ["fish", "lion", "bear", "wolf", "deer",
                  "frog", "hawk", "duck", "goat", "seal"]
    for word in test_words:
        if small_filter.might_contain(word):
            false_positives += 1
            print(f"   False positive: '{word}'")
    print(f"   False positives: {false_positives}/{len(test_words)}")

    print("\n=== Demo Complete ===")

if __name__ == "__main__":
    main()
