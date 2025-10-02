# Design and Analysis of Algorithms (DAA) Project

## Overview
This project contains comprehensive implementations of various algorithms and data structures studied in Design and Analysis of Algorithms course. Each implementation includes detailed time and space complexity analysis, performance comparisons, and practical applications.

## 🚀 Project Structure

```
DAA.PROJECT/
├── README.md
├── requirements.txt
├── sorting/
│   ├── bubble_sort.py          # O(n²) sorting algorithm
│   ├── merge_sort.py           # O(n log n) divide-and-conquer
│   ├── quick_sort.py           # O(n log n) average case
│   ├── heap_sort.py            # O(n log n) heap-based sorting
│   └── sorting_comparison.py   # Performance comparison tool
├── searching/
│   ├── linear_search.py        # O(n) sequential search
│   ├── binary_search.py        # O(log n) divide-and-conquer
│   ├── interpolation_search.py # O(log log n) for uniform data
│   └── searching_comparison.py # Search algorithm comparison
├── graphs/
│   ├── graph_representation.py # Adjacency list/matrix/edge list
│   └── dfs_bfs.py             # Graph traversal algorithms
├── dynamic_programming/
│   ├── knapsack.py            # 0/1, unbounded, bounded knapsack
│   └── longest_common_subsequence.py # LCS with applications
├── data_structures/
│   ├── linked_list.py         # Singly, doubly, circular lists
│   ├── stack.py               # Array and linked implementations
│   ├── queue.py               # Multiple queue implementations
│   ├── binary_tree.py         # Binary tree and BST
│   └── heap.py                # Min/max heap with priority queue
├── tests/
│   └── test_all_algorithms.py # Comprehensive test suite
└── utils/
    └── complexity_analyzer.py # Algorithm complexity analysis
```

## 🔧 Installation and Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>
   cd DAA.PROJECT
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run tests to verify installation:**
   ```bash
   python tests/test_all_algorithms.py
   ```

## 📚 Algorithm Categories

### 1. Sorting Algorithms
| Algorithm | Time Complexity | Space Complexity | Best Use Case |
|-----------|----------------|------------------|---------------|
| **Bubble Sort** | O(n²) | O(1) | Educational purposes, small datasets |
| **Merge Sort** | O(n log n) | O(n) | Large datasets, stable sorting needed |
| **Quick Sort** | O(n log n) avg | O(log n) | General purpose, in-place sorting |
| **Heap Sort** | O(n log n) | O(1) | Guaranteed O(n log n), priority queues |

**Features:**
- Multiple implementation variants (recursive, iterative, optimized)
- Performance comparison tools
- Visualization of sorting process
- Best/worst/average case analysis

### 2. Searching Algorithms
| Algorithm | Time Complexity | Prerequisites | Best Use Case |
|-----------|----------------|---------------|---------------|
| **Linear Search** | O(n) | None | Unsorted data, small datasets |
| **Binary Search** | O(log n) | Sorted array | Large sorted datasets |
| **Interpolation Search** | O(log log n) | Uniformly distributed | Specialized sorted data |

**Features:**
- Sentinel-based optimizations
- Recursive and iterative implementations
- All occurrences finding
- Performance analysis tools

### 3. Graph Algorithms
- **Graph Representations**: Adjacency list, matrix, edge list
- **Traversal Algorithms**: DFS (recursive/iterative), BFS
- **Path Finding**: Shortest path, all paths
- **Graph Properties**: Connected components, cycle detection
- **Topological Sorting**: DFS and BFS-based approaches

**Features:**
- Multiple graph representation formats
- Comprehensive traversal implementations
- Cycle detection for directed/undirected graphs
- Connected components analysis

### 4. Dynamic Programming
- **0/1 Knapsack Problem**: Multiple solution approaches
- **Unbounded Knapsack**: Unlimited item usage
- **Bounded Knapsack**: Limited quantities
- **Longest Common Subsequence**: String analysis applications
- **Edit Distance**: String similarity measurement

**Features:**
- Recursive, memoized, and tabulated solutions
- Space optimization techniques
- Real-world applications (DNA analysis, file comparison)
- Performance comparison across approaches

### 5. Data Structures
| Structure | Operations | Time Complexity | Applications |
|-----------|------------|----------------|--------------|
| **Linked Lists** | Insert/Delete | O(1) at head | Dynamic memory allocation |
| **Stacks** | Push/Pop | O(1) | Expression evaluation, recursion |
| **Queues** | Enqueue/Dequeue | O(1) | BFS, task scheduling |
| **Binary Trees** | Search/Insert | O(log n) avg | Hierarchical data |
| **Heaps** | Extract-min/max | O(log n) | Priority queues |

**Features:**
- Multiple implementation variants
- Array-based and pointer-based implementations
- Comprehensive operation support
- Real-world applications and examples

## 🎯 Usage Examples

### Running Individual Algorithms
```python
# Sorting example
from sorting.merge_sort import merge_sort
arr = [64, 34, 25, 12, 22, 11, 90]
sorted_arr, stats = merge_sort(arr, verbose=True)
print(f"Sorted: {sorted_arr}")
print(f"Comparisons: {stats['comparisons']}")
```

### Performance Analysis
```python
# Compare sorting algorithms
from sorting.sorting_comparison import SortingComparator
comparator = SortingComparator()
results = comparator.comprehensive_comparison()
```

### Data Structure Usage
```python
# Binary Search Tree example
from data_structures.binary_tree import BinarySearchTree
bst = BinarySearchTree()
for value in [50, 30, 70, 20, 40]:
    bst.insert(value)
print(f"Inorder traversal: {bst.inorder_traversal()}")
```

## 🧪 Testing

The project includes a comprehensive test suite covering all algorithms and data structures:

```bash
# Run all tests
python tests/test_all_algorithms.py

# Run specific test categories
python -m unittest tests.test_all_algorithms.TestSortingAlgorithms
python -m unittest tests.test_all_algorithms.TestDataStructures
```

**Test Coverage:**
- ✅ All sorting algorithms with various input types
- ✅ Search algorithms with edge cases
- ✅ Data structure operations and edge cases
- ✅ Graph algorithms with different graph types
- ✅ Dynamic programming correctness
- ✅ Performance regression tests

## 📊 Complexity Analysis

Use the built-in complexity analyzer to study algorithm performance:

```python
from utils.complexity_analyzer import ComplexityAnalyzer, DataGenerators

analyzer = ComplexityAnalyzer()
algorithms = {'Bubble Sort': bubble_sort, 'Merge Sort': merge_sort}
results = analyzer.compare_algorithms(algorithms, DataGenerators.random_array, [100, 500, 1000])
analyzer.plot_complexity(results)
```

## 🎓 Learning Objectives

This project helps you understand:

### Algorithm Design Paradigms
- **Divide and Conquer**: Merge sort, binary search, quick sort
- **Dynamic Programming**: Knapsack, LCS, optimal substructure
- **Greedy Algorithms**: Huffman coding, activity selection
- **Graph Algorithms**: Traversal, shortest paths, connectivity

### Complexity Analysis
- **Time Complexity**: Big O notation, best/worst/average cases
- **Space Complexity**: Memory usage analysis
- **Trade-offs**: Time vs. space, simplicity vs. efficiency

### Practical Skills
- **Implementation**: Multiple approaches to same problem
- **Optimization**: Space and time optimizations
- **Testing**: Comprehensive test case design
- **Analysis**: Performance measurement and comparison

## 🛠️ Advanced Features

### Performance Visualization
- Complexity curve plotting
- Comparative performance analysis
- Memory usage tracking
- Growth rate estimation

### Real-world Applications
- **DNA Sequence Analysis**: Using LCS for genetic similarity
- **File Comparison**: Diff algorithms using dynamic programming
- **Network Routing**: Graph algorithms for path finding
- **Task Scheduling**: Priority queues and heap operations

### Optimization Techniques
- **Space Optimization**: Reduced memory usage in DP
- **Cache-friendly**: Locality-aware implementations
- **Parallel Processing**: Where applicable
- **Early Termination**: Optimized search strategies

## 📖 Documentation

Each module includes:
- **Algorithm Description**: Clear explanation of approach
- **Complexity Analysis**: Time and space complexity
- **Implementation Variants**: Different approaches
- **Usage Examples**: Practical demonstrations
- **Performance Notes**: When to use each algorithm

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Additional algorithms (A*, Dijkstra, more DP problems)
- Performance optimizations
- Better visualizations
- More comprehensive tests
- Documentation improvements

## 📝 License

This project is created for educational purposes. Feel free to use, modify, and distribute for learning and teaching.

## 🎉 Acknowledgments

This project implements classic algorithms from computer science literature, with implementations optimized for clarity and educational value while maintaining efficiency.

---

**Happy Learning! 🚀**

For questions or suggestions, please feel free to reach out or create an issue.
