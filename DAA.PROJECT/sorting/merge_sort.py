"""
Merge Sort Implementation
Time Complexity: O(n log n) - all cases
Space Complexity: O(n)
"""

import time
from typing import List, Tuple

def merge_sort(arr: List[int], verbose: bool = False) -> Tuple[List[int], dict]:
    """
    Sorts an array using merge sort algorithm.
    
    Args:
        arr: List of integers to sort
        verbose: If True, prints each step of sorting
    
    Returns:
        Tuple of (sorted_array, statistics)
    """
    stats = {'comparisons': 0, 'merges': 0, 'algorithm': 'Merge Sort'}
    start_time = time.time()
    
    if verbose:
        print(f"Initial array: {arr}")
    
    def merge(left: List[int], right: List[int]) -> List[int]:
        """Merge two sorted arrays into one sorted array."""
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            stats['comparisons'] += 1
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        # Add remaining elements
        result.extend(left[i:])
        result.extend(right[j:])
        
        stats['merges'] += 1
        if verbose:
            print(f"Merged {left} and {right} -> {result}")
        
        return result
    
    def merge_sort_recursive(arr: List[int]) -> List[int]:
        """Recursive merge sort implementation."""
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = merge_sort_recursive(arr[:mid])
        right = merge_sort_recursive(arr[mid:])
        
        return merge(left, right)
    
    sorted_arr = merge_sort_recursive(arr.copy())
    end_time = time.time()
    
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        print(f"Final sorted array: {sorted_arr}")
        print(f"Statistics: {stats}")
    
    return sorted_arr, stats

def merge_sort_iterative(arr: List[int], verbose: bool = False) -> Tuple[List[int], dict]:
    """
    Iterative implementation of merge sort (bottom-up approach).
    
    Args:
        arr: List of integers to sort
        verbose: If True, prints each step of sorting
    
    Returns:
        Tuple of (sorted_array, statistics)
    """
    n = len(arr)
    arr_copy = arr.copy()
    stats = {'comparisons': 0, 'merges': 0, 'algorithm': 'Iterative Merge Sort'}
    start_time = time.time()
    
    if verbose:
        print(f"Initial array: {arr_copy}")
    
    def merge_inplace(arr: List[int], left: int, mid: int, right: int):
        """Merge two sorted subarrays in place."""
        # Create temporary arrays
        left_arr = arr[left:mid+1]
        right_arr = arr[mid+1:right+1]
        
        i = j = 0
        k = left
        
        while i < len(left_arr) and j < len(right_arr):
            stats['comparisons'] += 1
            if left_arr[i] <= right_arr[j]:
                arr[k] = left_arr[i]
                i += 1
            else:
                arr[k] = right_arr[j]
                j += 1
            k += 1
        
        # Copy remaining elements
        while i < len(left_arr):
            arr[k] = left_arr[i]
            i += 1
            k += 1
        
        while j < len(right_arr):
            arr[k] = right_arr[j]
            j += 1
            k += 1
        
        stats['merges'] += 1
        if verbose:
            print(f"Merged subarrays [{left}:{mid+1}] and [{mid+1}:{right+1}] -> {arr[left:right+1]}")
    
    # Start with subarrays of size 1, then 2, 4, 8, ...
    size = 1
    while size < n:
        # Pick starting point of left sub array
        left = 0
        while left < n - 1:
            # Calculate mid and right points
            mid = min(left + size - 1, n - 1)
            right = min(left + 2 * size - 1, n - 1)
            
            # Merge subarrays if mid is smaller than right
            if mid < right:
                merge_inplace(arr_copy, left, mid, right)
            
            left = left + 2 * size
        
        size = size * 2
        if verbose:
            print(f"After size {size//2}: {arr_copy}")
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        print(f"Final sorted array: {arr_copy}")
        print(f"Statistics: {stats}")
    
    return arr_copy, stats

def analyze_complexity():
    """
    Analyzes the time complexity of merge sort with different input sizes.
    """
    import random
    import matplotlib.pyplot as plt
    import math
    
    sizes = [10, 50, 100, 200, 500, 1000, 2000]
    times_recursive = []
    times_iterative = []
    comparisons_list = []
    theoretical_complexity = []
    
    print("Merge Sort Complexity Analysis")
    print("=" * 50)
    
    for size in sizes:
        # Generate random array
        arr = [random.randint(1, 1000) for _ in range(size)]
        
        # Test recursive merge sort
        _, stats_rec = merge_sort(arr.copy())
        times_recursive.append(stats_rec['time_taken'])
        
        # Test iterative merge sort
        _, stats_iter = merge_sort_iterative(arr.copy())
        times_iterative.append(stats_iter['time_taken'])
        
        comparisons_list.append(stats_rec['comparisons'])
        theoretical_complexity.append(size * math.log2(size))
        
        print(f"Size: {size:4d} | Recursive: {stats_rec['time_taken']:.6f}s | "
              f"Iterative: {stats_iter['time_taken']:.6f}s | Comparisons: {stats_rec['comparisons']:6d}")
    
    # Plot results
    plt.figure(figsize=(15, 5))
    
    plt.subplot(1, 3, 1)
    plt.plot(sizes, times_recursive, 'bo-', label='Recursive')
    plt.plot(sizes, times_iterative, 'ro-', label='Iterative')
    plt.xlabel('Input Size')
    plt.ylabel('Time (seconds)')
    plt.title('Merge Sort - Time Complexity')
    plt.legend()
    plt.grid(True)
    
    plt.subplot(1, 3, 2)
    plt.plot(sizes, comparisons_list, 'go-')
    plt.xlabel('Input Size')
    plt.ylabel('Number of Comparisons')
    plt.title('Merge Sort - Comparisons')
    plt.grid(True)
    
    plt.subplot(1, 3, 3)
    plt.plot(sizes, comparisons_list, 'go-', label='Actual')
    plt.plot(sizes, theoretical_complexity, 'r--', label='O(n log n)')
    plt.xlabel('Input Size')
    plt.ylabel('Operations')
    plt.title('Theoretical vs Actual Complexity')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('merge_sort_analysis.png')
    plt.show()

if __name__ == "__main__":
    # Example usage
    test_arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 4, 6, 1, 3],
        [1, 2, 3, 4, 5],  # Already sorted
        [5, 4, 3, 2, 1],  # Reverse sorted
        [42],             # Single element
        []                # Empty array
    ]
    
    print("MERGE SORT DEMONSTRATION")
    print("=" * 50)
    
    for i, arr in enumerate(test_arrays, 1):
        print(f"\nTest Case {i}: {arr}")
        
        # Test recursive implementation
        sorted_arr_rec, stats_rec = merge_sort(arr, verbose=True)
        print(f"Recursive Result: {sorted_arr_rec}")
        print(f"Recursive Stats: Comparisons: {stats_rec['comparisons']}, Merges: {stats_rec['merges']}")
        
        # Test iterative implementation
        sorted_arr_iter, stats_iter = merge_sort_iterative(arr, verbose=False)
        print(f"Iterative Result: {sorted_arr_iter}")
        print(f"Iterative Stats: Comparisons: {stats_iter['comparisons']}, Merges: {stats_iter['merges']}")
        
        print("-" * 30)
    
    # Performance comparison
    print("\nPerformance Comparison (Random Array of 1000 elements):")
    import random
    large_arr = [random.randint(1, 10000) for _ in range(1000)]
    
    _, stats_rec = merge_sort(large_arr.copy())
    _, stats_iter = merge_sort_iterative(large_arr.copy())
    
    print(f"Recursive Merge Sort: {stats_rec['comparisons']} comparisons, {stats_rec['time_taken']:.6f}s")
    print(f"Iterative Merge Sort: {stats_iter['comparisons']} comparisons, {stats_iter['time_taken']:.6f}s")
