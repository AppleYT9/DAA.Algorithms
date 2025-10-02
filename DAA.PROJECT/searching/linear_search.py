"""
Linear Search Implementation
Time Complexity: O(n) - worst case, O(1) - best case
Space Complexity: O(1)
"""

import time
from typing import List, Tuple, Optional, Any

def linear_search(arr: List[Any], target: Any, verbose: bool = False) -> Tuple[Optional[int], dict]:
    """
    Searches for a target element using linear search.
    
    Args:
        arr: List to search in
        target: Element to search for
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of (index_if_found_or_None, statistics)
    """
    stats = {'comparisons': 0, 'time_taken': 0, 'algorithm': 'Linear Search'}
    start_time = time.time()
    
    if verbose:
        print(f"Searching for {target} in array: {arr}")
    
    for i in range(len(arr)):
        stats['comparisons'] += 1
        
        if verbose:
            print(f"Comparing arr[{i}] = {arr[i]} with target {target}")
        
        if arr[i] == target:
            end_time = time.time()
            stats['time_taken'] = end_time - start_time
            
            if verbose:
                print(f"Found {target} at index {i}")
                print(f"Statistics: {stats}")
            
            return i, stats
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        print(f"{target} not found in the array")
        print(f"Statistics: {stats}")
    
    return None, stats

def linear_search_all_occurrences(arr: List[Any], target: Any, verbose: bool = False) -> Tuple[List[int], dict]:
    """
    Finds all occurrences of a target element using linear search.
    
    Args:
        arr: List to search in
        target: Element to search for
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of (list_of_indices, statistics)
    """
    stats = {'comparisons': 0, 'time_taken': 0, 'algorithm': 'Linear Search (All Occurrences)'}
    start_time = time.time()
    indices = []
    
    if verbose:
        print(f"Searching for all occurrences of {target} in array: {arr}")
    
    for i in range(len(arr)):
        stats['comparisons'] += 1
        
        if verbose:
            print(f"Comparing arr[{i}] = {arr[i]} with target {target}")
        
        if arr[i] == target:
            indices.append(i)
            if verbose:
                print(f"Found {target} at index {i}")
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    stats['occurrences_found'] = len(indices)
    
    if verbose:
        if indices:
            print(f"Found {target} at indices: {indices}")
        else:
            print(f"{target} not found in the array")
        print(f"Statistics: {stats}")
    
    return indices, stats

def linear_search_with_sentinel(arr: List[Any], target: Any, verbose: bool = False) -> Tuple[Optional[int], dict]:
    """
    Linear search with sentinel technique to reduce comparisons.
    
    Args:
        arr: List to search in (will be temporarily modified)
        target: Element to search for
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of (index_if_found_or_None, statistics)
    """
    if not arr:
        return None, {'comparisons': 0, 'time_taken': 0, 'algorithm': 'Linear Search (Sentinel)'}
    
    stats = {'comparisons': 0, 'time_taken': 0, 'algorithm': 'Linear Search (Sentinel)'}
    start_time = time.time()
    
    # Store the last element
    last_element = arr[-1]
    
    # Set sentinel
    arr[-1] = target
    
    if verbose:
        print(f"Searching for {target} with sentinel technique")
        print(f"Array with sentinel: {arr}")
    
    i = 0
    while arr[i] != target:
        stats['comparisons'] += 1
        if verbose:
            print(f"Comparing arr[{i}] = {arr[i]} with target {target}")
        i += 1
    
    # One final comparison to check if we found the target or reached sentinel
    stats['comparisons'] += 1
    
    # Restore the last element
    arr[-1] = last_element
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    # Check if target was found before the sentinel position or at the last position
    if i < len(arr) - 1 or arr[-1] == target:
        if verbose:
            print(f"Found {target} at index {i}")
            print(f"Statistics: {stats}")
        return i, stats
    else:
        if verbose:
            print(f"{target} not found in the array")
            print(f"Statistics: {stats}")
        return None, stats

def linear_search_recursive(arr: List[Any], target: Any, index: int = 0, verbose: bool = False) -> Tuple[Optional[int], dict]:
    """
    Recursive implementation of linear search.
    
    Args:
        arr: List to search in
        target: Element to search for
        index: Current index (for recursion)
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of (index_if_found_or_None, statistics)
    """
    # Initialize stats on first call
    if not hasattr(linear_search_recursive, 'stats'):
        linear_search_recursive.stats = {'comparisons': 0, 'time_taken': 0, 'algorithm': 'Linear Search (Recursive)'}
        linear_search_recursive.start_time = time.time()
        if verbose:
            print(f"Recursively searching for {target} in array: {arr}")
    
    # Base case: reached end of array
    if index >= len(arr):
        end_time = time.time()
        linear_search_recursive.stats['time_taken'] = end_time - linear_search_recursive.start_time
        
        result_stats = linear_search_recursive.stats.copy()
        
        # Clean up for next call
        delattr(linear_search_recursive, 'stats')
        delattr(linear_search_recursive, 'start_time')
        
        if verbose:
            print(f"{target} not found in the array")
            print(f"Statistics: {result_stats}")
        
        return None, result_stats
    
    linear_search_recursive.stats['comparisons'] += 1
    
    if verbose:
        print(f"Recursively comparing arr[{index}] = {arr[index]} with target {target}")
    
    # Base case: found the target
    if arr[index] == target:
        end_time = time.time()
        linear_search_recursive.stats['time_taken'] = end_time - linear_search_recursive.start_time
        
        result_stats = linear_search_recursive.stats.copy()
        
        # Clean up for next call
        delattr(linear_search_recursive, 'stats')
        delattr(linear_search_recursive, 'start_time')
        
        if verbose:
            print(f"Found {target} at index {index}")
            print(f"Statistics: {result_stats}")
        
        return index, result_stats
    
    # Recursive case: search in the rest of the array
    return linear_search_recursive(arr, target, index + 1, verbose)

def analyze_complexity():
    """
    Analyzes the time complexity of linear search with different input scenarios.
    """
    import random
    import matplotlib.pyplot as plt
    
    sizes = [100, 500, 1000, 2000, 5000, 10000]
    
    # Different search scenarios
    scenarios = {
        'Best Case (First Element)': lambda arr: arr[0],
        'Average Case (Middle Element)': lambda arr: arr[len(arr) // 2],
        'Worst Case (Last Element)': lambda arr: arr[-1],
        'Not Found': lambda arr: max(arr) + 1
    }
    
    results = {scenario: {'times': [], 'comparisons': []} for scenario in scenarios}
    
    print("Linear Search Complexity Analysis")
    print("=" * 50)
    
    for scenario_name, target_generator in scenarios.items():
        print(f"\n{scenario_name}:")
        print("-" * 30)
        
        for size in sizes:
            # Generate random array
            arr = [random.randint(1, 1000) for _ in range(size)]
            target = target_generator(arr)
            
            # Perform search
            _, stats = linear_search(arr, target)
            results[scenario_name]['times'].append(stats['time_taken'])
            results[scenario_name]['comparisons'].append(stats['comparisons'])
            
            print(f"Size: {size:5d} | Time: {stats['time_taken']:.6f}s | Comparisons: {stats['comparisons']:5d}")
    
    # Plot results
    plt.figure(figsize=(15, 5))
    
    # Time complexity plot
    plt.subplot(1, 3, 1)
    for scenario in scenarios:
        plt.plot(sizes, results[scenario]['times'], 'o-', label=scenario)
    plt.xlabel('Input Size')
    plt.ylabel('Time (seconds)')
    plt.title('Linear Search - Time Complexity')
    plt.legend()
    plt.grid(True)
    
    # Comparisons plot
    plt.subplot(1, 3, 2)
    for scenario in scenarios:
        plt.plot(sizes, results[scenario]['comparisons'], 'o-', label=scenario)
    plt.xlabel('Input Size')
    plt.ylabel('Number of Comparisons')
    plt.title('Linear Search - Comparisons')
    plt.legend()
    plt.grid(True)
    
    # Implementation comparison
    plt.subplot(1, 3, 3)
    test_arr = [random.randint(1, 1000) for _ in range(1000)]
    target = test_arr[500]  # Middle element
    
    _, stats1 = linear_search(test_arr.copy(), target)
    _, stats2 = linear_search_with_sentinel(test_arr.copy(), target)
    _, stats3 = linear_search_recursive(test_arr.copy(), target)
    
    implementations = ['Standard', 'Sentinel', 'Recursive']
    times = [stats1['time_taken'], stats2['time_taken'], stats3['time_taken']]
    comparisons = [stats1['comparisons'], stats2['comparisons'], stats3['comparisons']]
    
    x = range(len(implementations))
    width = 0.35
    
    plt.bar([i - width/2 for i in x], times, width, label='Time (s)', alpha=0.8)
    plt.bar([i + width/2 for i in x], [c/1000 for c in comparisons], width, label='Comparisons/1000', alpha=0.8)
    
    plt.xlabel('Implementation')
    plt.ylabel('Performance')
    plt.title('Implementation Comparison')
    plt.xticks(x, implementations)
    plt.legend()
    
    plt.tight_layout()
    plt.savefig('linear_search_analysis.png')
    plt.show()

if __name__ == "__main__":
    # Example usage
    test_arrays = [
        ([64, 34, 25, 12, 22, 11, 90], 22),
        ([5, 2, 4, 6, 1, 3], 4),
        ([1, 2, 3, 4, 5], 6),  # Not found
        ([42], 42),            # Single element
        ([], 5),               # Empty array
        ([3, 3, 3, 3, 3], 3),  # Multiple occurrences
    ]
    
    print("LINEAR SEARCH DEMONSTRATION")
    print("=" * 50)
    
    for i, (arr, target) in enumerate(test_arrays, 1):
        print(f"\nTest Case {i}: Array: {arr}, Target: {target}")
        
        # Standard linear search
        result, stats = linear_search(arr, target, verbose=True)
        print(f"Standard Result: Index {result}")
        
        # Search all occurrences
        if arr:  # Skip empty array
            indices, stats_all = linear_search_all_occurrences(arr, target, verbose=False)
            print(f"All occurrences: {indices}")
        
        print("-" * 30)
    
    # Performance comparison
    print("\nPerformance Comparison (Array of 10000 elements):")
    large_arr = list(range(1, 10001))
    target = 5000  # Middle element
    
    _, stats1 = linear_search(large_arr.copy(), target)
    _, stats2 = linear_search_with_sentinel(large_arr.copy(), target)
    _, stats3 = linear_search_recursive(large_arr.copy(), target)
    
    print(f"Standard Linear Search: {stats1['comparisons']} comparisons, {stats1['time_taken']:.6f}s")
    print(f"Sentinel Linear Search: {stats2['comparisons']} comparisons, {stats2['time_taken']:.6f}s")
    print(f"Recursive Linear Search: {stats3['comparisons']} comparisons, {stats3['time_taken']:.6f}s")
