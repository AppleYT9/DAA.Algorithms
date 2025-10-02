"""
Bubble Sort Implementation
Time Complexity: O(n²) - worst and average case, O(n) - best case
Space Complexity: O(1)
"""

import time
from typing import List, Tuple

def bubble_sort(arr: List[int], verbose: bool = False) -> Tuple[List[int], dict]:
    """
    Sorts an array using bubble sort algorithm.
    
    Args:
        arr: List of integers to sort
        verbose: If True, prints each step of sorting
    
    Returns:
        Tuple of (sorted_array, statistics)
    """
    n = len(arr)
    arr_copy = arr.copy()
    comparisons = 0
    swaps = 0
    start_time = time.time()
    
    if verbose:
        print(f"Initial array: {arr_copy}")
    
    for i in range(n):
        swapped = False
        
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            comparisons += 1
            
            # Swap if the element found is greater than the next element
            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
                swaps += 1
                swapped = True
                
                if verbose:
                    print(f"Swapped {arr_copy[j + 1]} and {arr_copy[j]}: {arr_copy}")
        
        # If no swapping occurred, array is sorted
        if not swapped:
            break
    
    end_time = time.time()
    
    stats = {
        'comparisons': comparisons,
        'swaps': swaps,
        'time_taken': end_time - start_time,
        'algorithm': 'Bubble Sort'
    }
    
    if verbose:
        print(f"Final sorted array: {arr_copy}")
        print(f"Statistics: {stats}")
    
    return arr_copy, stats

def bubble_sort_optimized(arr: List[int]) -> Tuple[List[int], dict]:
    """
    Optimized bubble sort that stops early if array becomes sorted.
    
    Args:
        arr: List of integers to sort
    
    Returns:
        Tuple of (sorted_array, statistics)
    """
    n = len(arr)
    arr_copy = arr.copy()
    comparisons = 0
    swaps = 0
    start_time = time.time()
    
    for i in range(n):
        swapped = False
        
        for j in range(0, n - i - 1):
            comparisons += 1
            
            if arr_copy[j] > arr_copy[j + 1]:
                arr_copy[j], arr_copy[j + 1] = arr_copy[j + 1], arr_copy[j]
                swaps += 1
                swapped = True
        
        # Early termination if no swaps occurred
        if not swapped:
            break
    
    end_time = time.time()
    
    stats = {
        'comparisons': comparisons,
        'swaps': swaps,
        'time_taken': end_time - start_time,
        'algorithm': 'Optimized Bubble Sort'
    }
    
    return arr_copy, stats

def analyze_complexity():
    """
    Analyzes the time complexity of bubble sort with different input sizes.
    """
    import random
    import matplotlib.pyplot as plt
    
    sizes = [10, 50, 100, 200, 500, 1000]
    times = []
    comparisons_list = []
    
    print("Bubble Sort Complexity Analysis")
    print("=" * 40)
    
    for size in sizes:
        # Generate random array
        arr = [random.randint(1, 1000) for _ in range(size)]
        
        # Sort and measure
        _, stats = bubble_sort(arr)
        times.append(stats['time_taken'])
        comparisons_list.append(stats['comparisons'])
        
        print(f"Size: {size:4d} | Time: {stats['time_taken']:.6f}s | Comparisons: {stats['comparisons']:6d}")
    
    # Plot results
    plt.figure(figsize=(12, 5))
    
    plt.subplot(1, 2, 1)
    plt.plot(sizes, times, 'bo-')
    plt.xlabel('Input Size')
    plt.ylabel('Time (seconds)')
    plt.title('Bubble Sort - Time Complexity')
    plt.grid(True)
    
    plt.subplot(1, 2, 2)
    plt.plot(sizes, comparisons_list, 'ro-')
    plt.xlabel('Input Size')
    plt.ylabel('Number of Comparisons')
    plt.title('Bubble Sort - Comparisons')
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('bubble_sort_analysis.png')
    plt.show()

if __name__ == "__main__":
    # Example usage
    test_arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 4, 6, 1, 3],
        [1, 2, 3, 4, 5],  # Already sorted
        [5, 4, 3, 2, 1],  # Reverse sorted
        [42]              # Single element
    ]
    
    print("BUBBLE SORT DEMONSTRATION")
    print("=" * 50)
    
    for i, arr in enumerate(test_arrays, 1):
        print(f"\nTest Case {i}: {arr}")
        sorted_arr, stats = bubble_sort(arr, verbose=True)
        print(f"Result: {sorted_arr}")
        print(f"Comparisons: {stats['comparisons']}, Swaps: {stats['swaps']}")
        print("-" * 30)
    
    # Performance comparison
    print("\nPerformance Comparison (Random Array of 100 elements):")
    import random
    large_arr = [random.randint(1, 1000) for _ in range(100)]
    
    _, stats1 = bubble_sort(large_arr.copy())
    _, stats2 = bubble_sort_optimized(large_arr.copy())
    
    print(f"Standard Bubble Sort: {stats1['comparisons']} comparisons, {stats1['time_taken']:.6f}s")
    print(f"Optimized Bubble Sort: {stats2['comparisons']} comparisons, {stats2['time_taken']:.6f}s")
