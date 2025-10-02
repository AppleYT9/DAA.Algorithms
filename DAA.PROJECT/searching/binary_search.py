"""
Binary Search Implementation
Time Complexity: O(log n) - all cases
Space Complexity: O(1) - iterative, O(log n) - recursive
Note: Requires sorted array
"""

import time
import math
from typing import List, Tuple, Optional

def binary_search(arr: List[int], target: int, verbose: bool = False) -> Tuple[Optional[int], dict]:
    """
    Searches for a target element using binary search (iterative).
    
    Args:
        arr: Sorted list to search in
        target: Element to search for
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of (index_if_found_or_None, statistics)
    """
    stats = {'comparisons': 0, 'iterations': 0, 'time_taken': 0, 'algorithm': 'Binary Search (Iterative)'}
    start_time = time.time()
    
    left, right = 0, len(arr) - 1
    
    if verbose:
        print(f"Searching for {target} in sorted array: {arr}")
        print(f"Initial search range: [{left}, {right}]")
    
    while left <= right:
        stats['iterations'] += 1
        mid = left + (right - left) // 2  # Avoid overflow
        stats['comparisons'] += 1
        
        if verbose:
            print(f"Iteration {stats['iterations']}: left={left}, right={right}, mid={mid}")
            print(f"Comparing arr[{mid}] = {arr[mid]} with target {target}")
        
        if arr[mid] == target:
            end_time = time.time()
            stats['time_taken'] = end_time - start_time
            
            if verbose:
                print(f"Found {target} at index {mid}")
                print(f"Statistics: {stats}")
            
            return mid, stats
        
        elif arr[mid] < target:
            left = mid + 1
            if verbose:
                print(f"Target is larger, searching right half: [{left}, {right}]")
        else:
            right = mid - 1
            if verbose:
                print(f"Target is smaller, searching left half: [{left}, {right}]")
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        print(f"{target} not found in the array")
        print(f"Statistics: {stats}")
    
    return None, stats

def binary_search_recursive(arr: List[int], target: int, left: int = None, right: int = None, 
                           verbose: bool = False) -> Tuple[Optional[int], dict]:
    """
    Recursive implementation of binary search.
    
    Args:
        arr: Sorted list to search in
        target: Element to search for
        left: Left boundary (for recursion)
        right: Right boundary (for recursion)
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of (index_if_found_or_None, statistics)
    """
    # Initialize on first call
    if left is None:
        left = 0
    if right is None:
        right = len(arr) - 1
    
    # Initialize stats on first call
    if not hasattr(binary_search_recursive, 'stats'):
        binary_search_recursive.stats = {'comparisons': 0, 'iterations': 0, 'time_taken': 0, 
                                        'algorithm': 'Binary Search (Recursive)'}
        binary_search_recursive.start_time = time.time()
        if verbose:
            print(f"Recursively searching for {target} in sorted array: {arr}")
    
    binary_search_recursive.stats['iterations'] += 1
    
    # Base case: search space is empty
    if left > right:
        end_time = time.time()
        binary_search_recursive.stats['time_taken'] = end_time - binary_search_recursive.start_time
        
        result_stats = binary_search_recursive.stats.copy()
        
        # Clean up for next call
        delattr(binary_search_recursive, 'stats')
        delattr(binary_search_recursive, 'start_time')
        
        if verbose:
            print(f"{target} not found in the array")
            print(f"Statistics: {result_stats}")
        
        return None, result_stats
    
    mid = left + (right - left) // 2
    binary_search_recursive.stats['comparisons'] += 1
    
    if verbose:
        print(f"Recursive iteration {binary_search_recursive.stats['iterations']}: "
              f"left={left}, right={right}, mid={mid}")
        print(f"Comparing arr[{mid}] = {arr[mid]} with target {target}")
    
    if arr[mid] == target:
        end_time = time.time()
        binary_search_recursive.stats['time_taken'] = end_time - binary_search_recursive.start_time
        
        result_stats = binary_search_recursive.stats.copy()
        
        # Clean up for next call
        delattr(binary_search_recursive, 'stats')
        delattr(binary_search_recursive, 'start_time')
        
        if verbose:
            print(f"Found {target} at index {mid}")
            print(f"Statistics: {result_stats}")
        
        return mid, result_stats
    
    elif arr[mid] < target:
        if verbose:
            print(f"Target is larger, searching right half: [{mid + 1}, {right}]")
        return binary_search_recursive(arr, target, mid + 1, right, verbose)
    else:
        if verbose:
            print(f"Target is smaller, searching left half: [{left}, {mid - 1}]")
        return binary_search_recursive(arr, target, left, mid - 1, verbose)

def binary_search_leftmost(arr: List[int], target: int, verbose: bool = False) -> Tuple[Optional[int], dict]:
    """
    Finds the leftmost occurrence of target in a sorted array with duplicates.
    
    Args:
        arr: Sorted list to search in (may contain duplicates)
        target: Element to search for
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of (leftmost_index_if_found_or_None, statistics)
    """
    stats = {'comparisons': 0, 'iterations': 0, 'time_taken': 0, 'algorithm': 'Binary Search (Leftmost)'}
    start_time = time.time()
    
    left, right = 0, len(arr) - 1
    result = None
    
    if verbose:
        print(f"Searching for leftmost occurrence of {target} in sorted array: {arr}")
    
    while left <= right:
        stats['iterations'] += 1
        mid = left + (right - left) // 2
        stats['comparisons'] += 1
        
        if verbose:
            print(f"Iteration {stats['iterations']}: left={left}, right={right}, mid={mid}")
            print(f"Comparing arr[{mid}] = {arr[mid]} with target {target}")
        
        if arr[mid] == target:
            result = mid  # Found a match, but continue searching left
            right = mid - 1
            if verbose:
                print(f"Found match at {mid}, searching for leftmost occurrence in [{left}, {right}]")
        elif arr[mid] < target:
            left = mid + 1
            if verbose:
                print(f"Target is larger, searching right half: [{left}, {right}]")
        else:
            right = mid - 1
            if verbose:
                print(f"Target is smaller, searching left half: [{left}, {right}]")
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        if result is not None:
            print(f"Leftmost occurrence of {target} found at index {result}")
        else:
            print(f"{target} not found in the array")
        print(f"Statistics: {stats}")
    
    return result, stats

def binary_search_rightmost(arr: List[int], target: int, verbose: bool = False) -> Tuple[Optional[int], dict]:
    """
    Finds the rightmost occurrence of target in a sorted array with duplicates.
    
    Args:
        arr: Sorted list to search in (may contain duplicates)
        target: Element to search for
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of (rightmost_index_if_found_or_None, statistics)
    """
    stats = {'comparisons': 0, 'iterations': 0, 'time_taken': 0, 'algorithm': 'Binary Search (Rightmost)'}
    start_time = time.time()
    
    left, right = 0, len(arr) - 1
    result = None
    
    if verbose:
        print(f"Searching for rightmost occurrence of {target} in sorted array: {arr}")
    
    while left <= right:
        stats['iterations'] += 1
        mid = left + (right - left) // 2
        stats['comparisons'] += 1
        
        if verbose:
            print(f"Iteration {stats['iterations']}: left={left}, right={right}, mid={mid}")
            print(f"Comparing arr[{mid}] = {arr[mid]} with target {target}")
        
        if arr[mid] == target:
            result = mid  # Found a match, but continue searching right
            left = mid + 1
            if verbose:
                print(f"Found match at {mid}, searching for rightmost occurrence in [{left}, {right}]")
        elif arr[mid] < target:
            left = mid + 1
            if verbose:
                print(f"Target is larger, searching right half: [{left}, {right}]")
        else:
            right = mid - 1
            if verbose:
                print(f"Target is smaller, searching left half: [{left}, {right}]")
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        if result is not None:
            print(f"Rightmost occurrence of {target} found at index {result}")
        else:
            print(f"{target} not found in the array")
        print(f"Statistics: {stats}")
    
    return result, stats

def binary_search_range(arr: List[int], target: int, verbose: bool = False) -> Tuple[Tuple[Optional[int], Optional[int]], dict]:
    """
    Finds the range (start and end indices) of all occurrences of target.
    
    Args:
        arr: Sorted list to search in (may contain duplicates)
        target: Element to search for
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of ((start_index, end_index), combined_statistics)
    """
    if verbose:
        print(f"Finding range of {target} in sorted array: {arr}")
    
    # Find leftmost occurrence
    left_idx, left_stats = binary_search_leftmost(arr, target, verbose)
    
    if left_idx is None:
        # Target not found
        combined_stats = left_stats.copy()
        combined_stats['algorithm'] = 'Binary Search (Range)'
        return (None, None), combined_stats
    
    # Find rightmost occurrence
    right_idx, right_stats = binary_search_rightmost(arr, target, verbose)
    
    # Combine statistics
    combined_stats = {
        'comparisons': left_stats['comparisons'] + right_stats['comparisons'],
        'iterations': left_stats['iterations'] + right_stats['iterations'],
        'time_taken': left_stats['time_taken'] + right_stats['time_taken'],
        'algorithm': 'Binary Search (Range)'
    }
    
    if verbose:
        print(f"Range of {target}: [{left_idx}, {right_idx}]")
        print(f"Combined Statistics: {combined_stats}")
    
    return (left_idx, right_idx), combined_stats

def analyze_complexity():
    """
    Analyzes the time complexity of binary search with different input scenarios.
    """
    import random
    import matplotlib.pyplot as plt
    
    sizes = [100, 500, 1000, 2000, 5000, 10000, 20000]
    
    # Different search scenarios
    scenarios = {
        'Best Case (Middle Element)': lambda arr: arr[len(arr) // 2],
        'Average Case (Random Element)': lambda arr: random.choice(arr),
        'Worst Case (Not Found)': lambda arr: max(arr) + 1
    }
    
    results = {scenario: {'times': [], 'comparisons': [], 'iterations': []} for scenario in scenarios}
    theoretical_log = []
    
    print("Binary Search Complexity Analysis")
    print("=" * 50)
    
    for scenario_name, target_generator in scenarios.items():
        print(f"\n{scenario_name}:")
        print("-" * 30)
        
        for size in sizes:
            # Generate sorted array
            arr = sorted([random.randint(1, 1000) for _ in range(size)])
            target = target_generator(arr)
            
            # Perform search
            _, stats = binary_search(arr, target)
            results[scenario_name]['times'].append(stats['time_taken'])
            results[scenario_name]['comparisons'].append(stats['comparisons'])
            results[scenario_name]['iterations'].append(stats['iterations'])
            
            if scenario_name == 'Best Case (Middle Element)':  # Calculate theoretical only once
                theoretical_log.append(math.log2(size))
            
            print(f"Size: {size:5d} | Time: {stats['time_taken']:.6f}s | "
                  f"Comparisons: {stats['comparisons']:2d} | Iterations: {stats['iterations']:2d}")
    
    # Plot results
    plt.figure(figsize=(15, 10))
    
    # Time complexity
    plt.subplot(2, 2, 1)
    for scenario in scenarios:
        plt.plot(sizes, results[scenario]['times'], 'o-', label=scenario)
    plt.xlabel('Input Size')
    plt.ylabel('Time (seconds)')
    plt.title('Binary Search - Time Complexity')
    plt.legend()
    plt.grid(True)
    
    # Comparisons
    plt.subplot(2, 2, 2)
    for scenario in scenarios:
        plt.plot(sizes, results[scenario]['comparisons'], 'o-', label=scenario)
    plt.plot(sizes, theoretical_log, 'r--', label='Theoretical O(log n)')
    plt.xlabel('Input Size')
    plt.ylabel('Number of Comparisons')
    plt.title('Binary Search - Comparisons vs Theoretical')
    plt.legend()
    plt.grid(True)
    
    # Implementation comparison
    plt.subplot(2, 2, 3)
    test_size = 10000
    test_arr = sorted([random.randint(1, 1000) for _ in range(test_size)])
    target = test_arr[test_size // 2]  # Middle element
    
    _, stats1 = binary_search(test_arr, target)
    _, stats2 = binary_search_recursive(test_arr, target)
    _, stats3 = binary_search_leftmost(test_arr, target)
    _, stats4 = binary_search_rightmost(test_arr, target)
    
    implementations = ['Iterative', 'Recursive', 'Leftmost', 'Rightmost']
    times = [stats1['time_taken'], stats2['time_taken'], stats3['time_taken'], stats4['time_taken']]
    comparisons = [stats1['comparisons'], stats2['comparisons'], stats3['comparisons'], stats4['comparisons']]
    
    x = range(len(implementations))
    width = 0.35
    
    plt.bar([i - width/2 for i in x], times, width, label='Time (s)', alpha=0.8)
    plt.bar([i + width/2 for i in x], [c/10 for c in comparisons], width, label='Comparisons/10', alpha=0.8)
    
    plt.xlabel('Implementation')
    plt.ylabel('Performance')
    plt.title('Implementation Comparison')
    plt.xticks(x, implementations, rotation=45)
    plt.legend()
    
    # Array size vs log(n)
    plt.subplot(2, 2, 4)
    plt.plot(sizes, [math.log2(s) for s in sizes], 'b-', label='log₂(n)')
    plt.plot(sizes, results['Average Case (Random Element)']['comparisons'], 'ro-', label='Actual Comparisons')
    plt.xlabel('Input Size')
    plt.ylabel('Comparisons / log₂(n)')
    plt.title('Binary Search Efficiency')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('binary_search_analysis.png')
    plt.show()

if __name__ == "__main__":
    # Example usage
    test_cases = [
        ([1, 3, 5, 7, 9, 11, 13, 15, 17, 19], 7),      # Found
        ([1, 3, 5, 7, 9, 11, 13, 15, 17, 19], 4),      # Not found
        ([1, 2, 3, 4, 5], 1),                          # First element
        ([1, 2, 3, 4, 5], 5),                          # Last element
        ([42], 42),                                     # Single element
        ([1, 2, 2, 2, 3, 4, 5], 2),                   # Multiple occurrences
        ([], 5)                                         # Empty array
    ]
    
    print("BINARY SEARCH DEMONSTRATION")
    print("=" * 50)
    
    for i, (arr, target) in enumerate(test_cases, 1):
        print(f"\nTest Case {i}: Array: {arr}, Target: {target}")
        
        if not arr:  # Skip empty array for detailed demonstration
            result, stats = binary_search(arr, target)
            print(f"Result: Index {result}")
            continue
        
        # Standard binary search
        result, stats = binary_search(arr, target, verbose=True)
        print(f"Iterative Result: Index {result}")
        
        # Test with duplicates
        if 2 in arr and target == 2:  # Test range search for the duplicate case
            range_result, range_stats = binary_search_range(arr, target, verbose=False)
            print(f"Range of {target}: {range_result}")
        
        print("-" * 30)
    
    # Performance comparison
    print("\nPerformance Comparison (Sorted Array of 100000 elements):")
    large_arr = sorted(list(range(1, 100001)))
    target = 50000  # Middle element
    
    _, stats1 = binary_search(large_arr, target)
    _, stats2 = binary_search_recursive(large_arr, target)
    
    print(f"Iterative Binary Search: {stats1['comparisons']} comparisons, {stats1['time_taken']:.6f}s")
    print(f"Recursive Binary Search: {stats2['comparisons']} comparisons, {stats2['time_taken']:.6f}s")
    print(f"Theoretical minimum comparisons: {math.ceil(math.log2(len(large_arr)))}")
