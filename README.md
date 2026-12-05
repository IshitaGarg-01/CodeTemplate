# C++ Code Template

A collection of C++ practice programs covering data structures, algorithms, and core programming concepts. Examples are organized by topic and are generally meant to be compiled individually.

## Topics

| Folder | Subject |
| --- | --- |
| `01basics` | Basics and memory |
| `02arrays` | Arrays, patterns, and sorting |
| `03subarrays` | Subarray techniques |
| `04strings` | String algorithms |
| `05Bits` | Bit manipulation |
| `06Recursion` | Recursion |
| `07Backtracking` | Backtracking |
| `08LinkedList` | Linked lists |
| `09stack` | Stacks |
| `10queues` | Queues |
| `11twopointers` | Two-pointer techniques |
| `12slidingwindow` | Sliding-window techniques |
| `13BinaryTrees` | Binary trees |
| `14BinarySearchTree` | Binary search trees |
| `15BinarySearch` | Binary search |
| `16Heaps` | Heaps |
| `17greedy` | Greedy algorithms |
| `18Graph` | Graph algorithms and related structures |
| `19DP` | Dynamic programming |
| `20Trie` | Tries |
| `21LLD` | Low-level design |
| `22Concurrency` | Concurrency |

The `leetcode-companywise-interview-questions-master` directory contains additional company-wise interview-question material.

## Compile an example

Compile one `.cpp` file at a time. For example, from the repository root:

```sh
g++-15 -std=c++17 01basics/00basics.cpp -o /tmp/cpp-example
/tmp/cpp-example
```

The VS Code `build cpp` task also uses `g++-15` and C++17. Open a source file and run **Tasks: Run Build Task** to build the active file; the executable is written beside that source file.