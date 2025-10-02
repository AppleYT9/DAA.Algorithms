"""
Heap Sort Implementation
Time Complexity: O(n log n) - all cases
Space Complexity: O(1)
"""

import time
from typing import List, Tuple

def heap_sort(arr: List[int], verbose: bool = False) -> Tuple[List[int], dict]:
    """
    Sorts an array using heap sort algorithm.
    
    Args:
        arr: List of integers to sort
        verbose: If True, prints each step of sorting
    
    Returns:
        Tuple of (sorted_array, statistics)
    """
    stats = {'comparisons': 0, 'swaps': 0, 'heapify_calls': 0, 'algorithm': 'Heap Sort'}
    start_time = time.time()
    arr_copy = arr.copy()
    n = len(arr_copy)
    
    if verbose:
        print(f"Initial array: {arr_copy}")
    
    def heapify(arr: List[int], n: int, i: int):
        """
        Maintains the max heap property for subtree rooted at index i.
        
        Args:
            arr: Array to heapify
            n: Size of heap
            i: Root index of subtree
        """
        stats['heapify_calls'] += 1
        largest = i  # Initialize largest as root
        left = 2 * i + 1  # Left child
        right = 2 * i + 2  # Right child
        
        # Check if left child exists and is greater than root
        if left < n:
            stats['comparisons'] += 1
            if arr[left] > arr[largest]:
                largest = left
        
        # Check if right child exists and is greater than largest so far
        if right < n:
            stats['comparisons'] += 1
            if arr[right] > arr[largest]:
                largest = right
        
        # If largest is not root, swap and continue heapifying
        if largest != i:
            arr[i], arr[largest] = arr[largest], arr[i]
            stats['swaps'] += 1
            
            if verbose:
                print(f"Heapify: Swapped {arr[largest]} and {arr[i]} at indices {i} and {largest}")
                print(f"Current heap: {arr}")
            
            # Recursively heapify the affected subtree
            heapify(arr, n, largest)
    
    # Build max heap (rearrange array)
    if verbose:
        print("\nBuilding max heap...")
    
    # Start from last non-leaf node and heapify each node
    for i in range(n // 2 - 1, -1, -1):
        heapify(arr_copy, n, i)
        if verbose:
            print(f"After heapifying node {i}: {arr_copy}")
    
    if verbose:
        print(f"Max heap built: {arr_copy}")
        print("\nExtracting elements from heap...")
    
    # Extract elements from heap one by one
    for i in range(n - 1, 0, -1):
        # Move current root (maximum) to end
        arr_copy[0], arr_copy[i] = arr_copy[i], arr_copy[0]
        stats['swaps'] += 1
        
        if verbose:
            print(f"Extracted {arr_copy[i]} (max element)")
            print(f"Array after extraction: {arr_copy}")
        
        # Call heapify on the reduced heap
        heapify(arr_copy, i, 0)
        
        if verbose:
            print(f"Heap after heapifying: {arr_copy[:i]} | Sorted: {arr_copy[i:]}")
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        print(f"Final sorted array: {arr_copy}")
        print(f"Statistics: {stats}")
    
    return arr_copy, stats

def heap_sort_iterative_heapify(arr: List[int], verbose: bool = False) -> Tuple[List[int], dict]:
    """
    Heap sort with iterative heapify to avoid recursion overhead.
    
    Args:
        arr: List of integers to sort
        verbose: If True, prints each step of sorting
    
    Returns:
        Tuple of (sorted_array, statistics)
    """
    stats = {'comparisons': 0, 'swaps': 0, 'heapify_calls': 0, 'algorithm': 'Heap Sort (Iterative)'}
    start_time = time.time()
    arr_copy = arr.copy()
    n = len(arr_copy)
    
    if verbose:
        print(f"Initial array: {arr_copy}")
    
    def heapify_iterative(arr: List[int], n: int, start: int):
        """Iterative version of heapify."""
        stats['heapify_calls'] += 1
        i = start
        
        while True:
            largest = i
            left = 2 * i + 1
            right = 2 * i + 2
            
            # Check left child
            if left < n:
                stats['comparisons'] += 1
                if arr[left] > arr[largest]:
                    largest = left
            
            # Check right child
            if right < n:
                stats['comparisons'] += 1
                if arr[right] > arr[largest]:
                    largest = right
            
            # If no change, heap property is satisfied
            if largest == i:
                break
            
            # Swap and continue
            arr[i], arr[largest] = arr[largest], arr[i]
            stats['swaps'] += 1
            
            if verbose:
                print(f"Iterative heapify: Swapped {arr[largest]} and {arr[i]}")
            
            i = largest
    
    # Build max heap
    if verbose:
        print("\nBuilding max heap (iterative)...")
    
    for i in range(n // 2 - 1, -1, -1):
        heapify_iterative(arr_copy, n, i)
    
    if verbose:
        print(f"Max heap built: {arr_copy}")
    
    # Extract elements
    for i in range(n - 1, 0, -1):
        arr_copy[0], arr_copy[i] = arr_copy[i], arr_copy[0]
        stats['swaps'] += 1
        heapify_iterative(arr_copy, i, 0)
        
        if verbose:
            print(f"Extracted {arr_copy[i]}: {arr_copy}")
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    return arr_copy, stats

class MinHeap:
    """Min heap implementation for heap sort (ascending order)."""
    
    def __init__(self):
        self.heap = []
        self.stats = {'comparisons': 0, 'swaps': 0, 'operations': 0}
    
    def parent(self, i):
        return (i - 1) // 2
    
    def left_child(self, i):
        return 2 * i + 1
    
    def right_child(self, i):
        return 2 * i + 2
    
    def insert(self, key):
        """Insert a key into the heap."""
        self.stats['operations'] += 1
        self.heap.append(key)
        self._heapify_up(len(self.heap) - 1)
    
    def extract_min(self):
        """Extract the minimum element from the heap."""
        if not self.heap:
            return None
        
        self.stats['operations'] += 1
        if len(self.heap) == 1:
            return self.heap.pop()
        
        # Store minimum value
        min_val = self.heap[0]
        
        # Replace root with last element
        self.heap[0] = self.heap.pop()
        self.stats['swaps'] += 1
        
        # Heapify down from root
        self._heapify_down(0)
        
        return min_val
    
    def _heapify_up(self, i):
        """Maintain heap property by moving element up."""
        while i > 0:
            parent_idx = self.parent(i)
            self.stats['comparisons'] += 1
            
            if self.heap[i] < self.heap[parent_idx]:
                self.heap[i], self.heap[parent_idx] = self.heap[parent_idx], self.heap[i]
                self.stats['swaps'] += 1
                i = parent_idx
            else:
                break
    
    def _heapify_down(self, i):
        """Maintain heap property by moving element down."""
        while True:
            smallest = i
            left = self.left_child(i)
            right = self.right_child(i)
            
            # Check left child
            if left < len(self.heap):
                self.stats['comparisons'] += 1
                if self.heap[left] < self.heap[smallest]:
                    smallest = left
            
            # Check right child
            if right < len(self.heap):
                self.stats['comparisons'] += 1
                if self.heap[right] < self.heap[smallest]:
                    smallest = right
            
            # If no change needed
            if smallest == i:
                break
            
            # Swap and continue
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            self.stats['swaps'] += 1
            i = smallest

def heap_sort_with_heap_class(arr: List[int], verbose: bool = False) -> Tuple[List[int], dict]:
    """
    Heap sort using a separate MinHeap class.
    
    Args:
        arr: List of integers to sort
        verbose: If True, prints each step of sorting
    
    Returns:
        Tuple of (sorted_array, statistics)
    """
    start_time = time.time()
    min_heap = MinHeap()
    
    if verbose:
        print(f"Initial array: {arr}")
        print("Building heap by inserting elements...")
    
    # Insert all elements into heap
    for element in arr:
        min_heap.insert(element)
        if verbose:
            print(f"Inserted {element}: {min_heap.heap}")
    
    # Extract all elements in sorted order
    sorted_arr = []
    if verbose:
        print("Extracting elements in sorted order...")
    
    while min_heap.heap:
        min_element = min_heap.extract_min()
        sorted_arr.append(min_element)
        if verbose:
            print(f"Extracted {min_element}: remaining heap {min_heap.heap}")
    
    end_time = time.time()
    
    stats = min_heap.stats.copy()
    stats['time_taken'] = end_time - start_time
    stats['algorithm'] = 'Heap Sort (with MinHeap class)'
    
    if verbose:
        print(f"Final sorted array: {sorted_arr}")
        print(f"Statistics: {stats}")
    
    return sorted_arr, stats

def analyze_complexity():
    """
    Analyzes the time complexity of heap sort with different input scenarios.
    """
    import random
    import matplotlib.pyplot as plt
    import math
    
    sizes = [10, 50, 100, 200, 500, 1000, 2000]
    
    scenarios = {
        'Random': lambda size: [random.randint(1, 1000) for _ in range(size)],
        'Sorted': lambda size: list(range(1, size + 1)),
        'Reverse Sorted': lambda size: list(range(size, 0, -1)),
        'Nearly Sorted': lambda size: sorted([random.randint(1, 1000) for _ in range(size)])[:size//10] + 
                                            sorted([random.randint(1, 1000) for _ in range(size)])[size//10:]
    }
    
    results = {scenario: {'times': [], 'comparisons': []} for scenario in scenarios}
    theoretical = []
    
    print("Heap Sort Complexity Analysis")
    print("=" * 50)
    
    for scenario_name, generator in scenarios.items():
        print(f"\n{scenario_name} Arrays:")
        print("-" * 30)
        
        for size in sizes:
            arr = generator(size)
            
            _, stats = heap_sort(arr.copy())
            results[scenario_name]['times'].append(stats['time_taken'])
            results[scenario_name]['comparisons'].append(stats['comparisons'])
            
            if scenario_name == 'Random':  # Calculate theoretical only once
                theoretical.append(size * math.log2(size))
            
            print(f"Size: {size:4d} | Time: {stats['time_taken']:.6f}s | Comparisons: {stats['comparisons']:6d}")
    
    # Plot results
    plt.figure(figsize=(15, 10))
    
    # Time complexity
    plt.subplot(2, 2, 1)
    for scenario in scenarios:
        plt.plot(sizes, results[scenario]['times'], 'o-', label=scenario)
    plt.xlabel('Input Size')
    plt.ylabel('Time (seconds)')
    plt.title('Heap Sort - Time Complexity')
    plt.legend()
    plt.grid(True)
    
    # Comparisons
    plt.subplot(2, 2, 2)
    for scenario in scenarios:
        plt.plot(sizes, results[scenario]['comparisons'], 'o-', label=scenario)
    plt.xlabel('Input Size')
    plt.ylabel('Number of Comparisons')
    plt.title('Heap Sort - Comparisons')
    plt.legend()
    plt.grid(True)
    
    # Theoretical vs actual
    plt.subplot(2, 2, 3)
    plt.plot(sizes, results['Random']['comparisons'], 'bo-', label='Actual')
    plt.plot(sizes, theoretical, 'r--', label='O(n log n)')
    plt.xlabel('Input Size')
    plt.ylabel('Operations')
    plt.title('Theoretical vs Actual Complexity')
    plt.legend()
    plt.grid(True)
    
    # Implementation comparison
    plt.subplot(2, 2, 4)
    test_arr = [random.randint(1, 1000) for _ in range(500)]
    
    _, stats1 = heap_sort(test_arr.copy())
    _, stats2 = heap_sort_iterative_heapify(test_arr.copy())
    _, stats3 = heap_sort_with_heap_class(test_arr.copy())
    
    implementations = ['Recursive', 'Iterative', 'Heap Class']
    times = [stats1['time_taken'], stats2['time_taken'], stats3['time_taken']]
    
    plt.bar(implementations, times)
    plt.ylabel('Time (seconds)')
    plt.title('Implementation Comparison')
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    plt.savefig('heap_sort_analysis.png')
    plt.show()

if __name__ == "__main__":
    # Example usage
    test_arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 4, 6, 1, 3],
        [1, 2, 3, 4, 5],  # Already sorted
        [5, 4, 3, 2, 1],  # Reverse sorted
        [42],             # Single element
        [3, 3, 3, 3, 3],  # All equal elements
        []                # Empty array
    ]
    
    print("HEAP SORT DEMONSTRATION")
    print("=" * 50)
    
    for i, arr in enumerate(test_arrays, 1):
        if not arr:  # Skip empty array for verbose output
            continue
            
        print(f"\nTest Case {i}: {arr}")
        
        # Test recursive implementation
        sorted_arr, stats = heap_sort(arr, verbose=True)
        print(f"Result: {sorted_arr}")
        print(f"Stats: Comparisons: {stats['comparisons']}, Swaps: {stats['swaps']}, Heapify calls: {stats['heapify_calls']}")
        
        print("-" * 30)
    
    # Performance comparison
    print("\nPerformance Comparison (Random Array of 1000 elements):")
    large_arr = [random.randint(1, 10000) for _ in range(1000)]
    
    _, stats1 = heap_sort(large_arr.copy())
    _, stats2 = heap_sort_iterative_heapify(large_arr.copy())
    _, stats3 = heap_sort_with_heap_class(large_arr.copy())
    
    print(f"Recursive Heap Sort: {stats1['comparisons']} comparisons, {stats1['time_taken']:.6f}s")
    print(f"Iterative Heap Sort: {stats2['comparisons']} comparisons, {stats2['time_taken']:.6f}s")
    print(f"Heap Class Sort: {stats3['comparisons']} comparisons, {stats3['time_taken']:.6f}s")
