"""
Quick Sort Implementation
Time Complexity: O(n log n) - average case, O(n²) - worst case
Space Complexity: O(log n) - average case, O(n) - worst case
"""

import time
import random
from typing import List, Tuple

def quick_sort(arr: List[int], verbose: bool = False) -> Tuple[List[int], dict]:
    """
    Sorts an array using quick sort algorithm.
    
    Args:
        arr: List of integers to sort
        verbose: If True, prints each step of sorting
    
    Returns:
        Tuple of (sorted_array, statistics)
    """
    stats = {'comparisons': 0, 'swaps': 0, 'partitions': 0, 'algorithm': 'Quick Sort'}
    start_time = time.time()
    arr_copy = arr.copy()
    
    if verbose:
        print(f"Initial array: {arr_copy}")
    
    def partition(arr: List[int], low: int, high: int) -> int:
        """
        Partitions the array around a pivot element.
        Returns the index of the pivot after partitioning.
        """
        pivot = arr[high]  # Choose last element as pivot
        i = low - 1  # Index of smaller element
        
        stats['partitions'] += 1
        if verbose:
            print(f"Partitioning [{low}:{high+1}] with pivot {pivot}")
        
        for j in range(low, high):
            stats['comparisons'] += 1
            
            # If current element is smaller than or equal to pivot
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                stats['swaps'] += 1
                
                if verbose and i != j:
                    print(f"  Swapped {arr[j]} and {arr[i]}: {arr[low:high+1]}")
        
        # Place pivot in correct position
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        stats['swaps'] += 1
        
        if verbose:
            print(f"  Pivot {pivot} placed at index {i + 1}: {arr[low:high+1]}")
        
        return i + 1
    
    def quick_sort_recursive(arr: List[int], low: int, high: int):
        """Recursive quick sort implementation."""
        if low < high:
            # Partition the array and get pivot index
            pi = partition(arr, low, high)
            
            # Recursively sort elements before and after partition
            quick_sort_recursive(arr, low, pi - 1)
            quick_sort_recursive(arr, pi + 1, high)
    
    quick_sort_recursive(arr_copy, 0, len(arr_copy) - 1)
    end_time = time.time()
    
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        print(f"Final sorted array: {arr_copy}")
        print(f"Statistics: {stats}")
    
    return arr_copy, stats

def quick_sort_randomized(arr: List[int], verbose: bool = False) -> Tuple[List[int], dict]:
    """
    Quick sort with randomized pivot selection to avoid worst-case performance.
    
    Args:
        arr: List of integers to sort
        verbose: If True, prints each step of sorting
    
    Returns:
        Tuple of (sorted_array, statistics)
    """
    stats = {'comparisons': 0, 'swaps': 0, 'partitions': 0, 'algorithm': 'Randomized Quick Sort'}
    start_time = time.time()
    arr_copy = arr.copy()
    
    if verbose:
        print(f"Initial array: {arr_copy}")
    
    def randomized_partition(arr: List[int], low: int, high: int) -> int:
        """Partition with random pivot selection."""
        # Choose random pivot and swap with last element
        random_index = random.randint(low, high)
        arr[random_index], arr[high] = arr[high], arr[random_index]
        
        if verbose:
            print(f"Random pivot {arr[high]} selected from index {random_index}")
        
        return partition(arr, low, high)
    
    def partition(arr: List[int], low: int, high: int) -> int:
        """Partitions the array around a pivot element."""
        pivot = arr[high]
        i = low - 1
        
        stats['partitions'] += 1
        if verbose:
            print(f"Partitioning [{low}:{high+1}] with pivot {pivot}")
        
        for j in range(low, high):
            stats['comparisons'] += 1
            
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                stats['swaps'] += 1
                
                if verbose and i != j:
                    print(f"  Swapped {arr[j]} and {arr[i]}")
        
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        stats['swaps'] += 1
        
        if verbose:
            print(f"  Pivot {pivot} placed at index {i + 1}")
        
        return i + 1
    
    def quick_sort_recursive(arr: List[int], low: int, high: int):
        """Recursive quick sort with randomized pivot."""
        if low < high:
            pi = randomized_partition(arr, low, high)
            quick_sort_recursive(arr, low, pi - 1)
            quick_sort_recursive(arr, pi + 1, high)
    
    quick_sort_recursive(arr_copy, 0, len(arr_copy) - 1)
    end_time = time.time()
    
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        print(f"Final sorted array: {arr_copy}")
        print(f"Statistics: {stats}")
    
    return arr_copy, stats

def quick_sort_iterative(arr: List[int], verbose: bool = False) -> Tuple[List[int], dict]:
    """
    Iterative implementation of quick sort using a stack.
    
    Args:
        arr: List of integers to sort
        verbose: If True, prints each step of sorting
    
    Returns:
        Tuple of (sorted_array, statistics)
    """
    stats = {'comparisons': 0, 'swaps': 0, 'partitions': 0, 'algorithm': 'Iterative Quick Sort'}
    start_time = time.time()
    arr_copy = arr.copy()
    
    if len(arr_copy) <= 1:
        stats['time_taken'] = time.time() - start_time
        return arr_copy, stats
    
    if verbose:
        print(f"Initial array: {arr_copy}")
    
    def partition(arr: List[int], low: int, high: int) -> int:
        """Partitions the array around a pivot element."""
        pivot = arr[high]
        i = low - 1
        
        stats['partitions'] += 1
        if verbose:
            print(f"Partitioning [{low}:{high+1}] with pivot {pivot}")
        
        for j in range(low, high):
            stats['comparisons'] += 1
            
            if arr[j] <= pivot:
                i += 1
                arr[i], arr[j] = arr[j], arr[i]
                stats['swaps'] += 1
        
        arr[i + 1], arr[high] = arr[high], arr[i + 1]
        stats['swaps'] += 1
        
        return i + 1
    
    # Create a stack and push initial values
    stack = [(0, len(arr_copy) - 1)]
    
    while stack:
        low, high = stack.pop()
        
        if low < high:
            # Partition the array
            pi = partition(arr_copy, low, high)
            
            # Push left and right subarrays to stack
            stack.append((low, pi - 1))
            stack.append((pi + 1, high))
            
            if verbose:
                print(f"Stack: {stack}")
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        print(f"Final sorted array: {arr_copy}")
        print(f"Statistics: {stats}")
    
    return arr_copy, stats

def analyze_complexity():
    """
    Analyzes the time complexity of quick sort with different input scenarios.
    """
    import matplotlib.pyplot as plt
    import numpy as np
    
    sizes = [10, 50, 100, 200, 500, 1000]
    
    # Test different scenarios
    scenarios = {
        'Random': lambda size: [random.randint(1, 1000) for _ in range(size)],
        'Sorted': lambda size: list(range(1, size + 1)),
        'Reverse Sorted': lambda size: list(range(size, 0, -1)),
        'Nearly Sorted': lambda size: list(range(1, size + 1))[::-1][:size//10] + list(range(1, size + 1))[size//10:]
    }
    
    results = {scenario: {'times': [], 'comparisons': []} for scenario in scenarios}
    
    print("Quick Sort Complexity Analysis")
    print("=" * 60)
    
    for scenario_name, generator in scenarios.items():
        print(f"\n{scenario_name} Arrays:")
        print("-" * 30)
        
        for size in sizes:
            arr = generator(size)
            
            # Test standard quick sort
            _, stats = quick_sort(arr.copy())
            results[scenario_name]['times'].append(stats['time_taken'])
            results[scenario_name]['comparisons'].append(stats['comparisons'])
            
            print(f"Size: {size:4d} | Time: {stats['time_taken']:.6f}s | Comparisons: {stats['comparisons']:6d}")
    
    # Plot results
    plt.figure(figsize=(15, 10))
    
    # Time complexity plot
    plt.subplot(2, 2, 1)
    for scenario in scenarios:
        plt.plot(sizes, results[scenario]['times'], 'o-', label=scenario)
    plt.xlabel('Input Size')
    plt.ylabel('Time (seconds)')
    plt.title('Quick Sort - Time Complexity')
    plt.legend()
    plt.grid(True)
    
    # Comparisons plot
    plt.subplot(2, 2, 2)
    for scenario in scenarios:
        plt.plot(sizes, results[scenario]['comparisons'], 'o-', label=scenario)
    plt.xlabel('Input Size')
    plt.ylabel('Number of Comparisons')
    plt.title('Quick Sort - Comparisons')
    plt.legend()
    plt.grid(True)
    
    # Compare implementations
    plt.subplot(2, 2, 3)
    test_arr = [random.randint(1, 1000) for _ in range(500)]
    
    _, stats1 = quick_sort(test_arr.copy())
    _, stats2 = quick_sort_randomized(test_arr.copy())
    _, stats3 = quick_sort_iterative(test_arr.copy())
    
    implementations = ['Standard', 'Randomized', 'Iterative']
    times = [stats1['time_taken'], stats2['time_taken'], stats3['time_taken']]
    comparisons = [stats1['comparisons'], stats2['comparisons'], stats3['comparisons']]
    
    plt.bar(implementations, times)
    plt.ylabel('Time (seconds)')
    plt.title('Implementation Comparison (500 elements)')
    plt.xticks(rotation=45)
    
    plt.subplot(2, 2, 4)
    plt.bar(implementations, comparisons)
    plt.ylabel('Comparisons')
    plt.title('Comparisons by Implementation')
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    plt.savefig('quick_sort_analysis.png')
    plt.show()

if __name__ == "__main__":
    # Example usage
    test_arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 2, 4, 6, 1, 3],
        [1, 2, 3, 4, 5],  # Already sorted (worst case)
        [5, 4, 3, 2, 1],  # Reverse sorted (worst case)
        [42],             # Single element
        [3, 3, 3, 3, 3]   # All equal elements
    ]
    
    print("QUICK SORT DEMONSTRATION")
    print("=" * 50)
    
    for i, arr in enumerate(test_arrays, 1):
        print(f"\nTest Case {i}: {arr}")
        
        # Test standard implementation
        sorted_arr, stats = quick_sort(arr, verbose=True)
        print(f"Standard Result: {sorted_arr}")
        print(f"Stats: Comparisons: {stats['comparisons']}, Swaps: {stats['swaps']}, Partitions: {stats['partitions']}")
        
        print("-" * 30)
    
    # Performance comparison
    print("\nPerformance Comparison (Random Array of 1000 elements):")
    large_arr = [random.randint(1, 10000) for _ in range(1000)]
    
    _, stats1 = quick_sort(large_arr.copy())
    _, stats2 = quick_sort_randomized(large_arr.copy())
    _, stats3 = quick_sort_iterative(large_arr.copy())
    
    print(f"Standard Quick Sort: {stats1['comparisons']} comparisons, {stats1['time_taken']:.6f}s")
    print(f"Randomized Quick Sort: {stats2['comparisons']} comparisons, {stats2['time_taken']:.6f}s")
    print(f"Iterative Quick Sort: {stats3['comparisons']} comparisons, {stats3['time_taken']:.6f}s")
