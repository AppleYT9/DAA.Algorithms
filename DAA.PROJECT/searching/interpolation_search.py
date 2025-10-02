"""
Interpolation Search Implementation
Time Complexity: O(log log n) - uniformly distributed data, O(n) - worst case
Space Complexity: O(1)
Note: Requires sorted array with uniformly distributed values
"""

import time
from typing import List, Tuple, Optional

def interpolation_search(arr: List[int], target: int, verbose: bool = False) -> Tuple[Optional[int], dict]:
    """
    Searches for a target element using interpolation search.
    
    Args:
        arr: Sorted list with uniformly distributed values
        target: Element to search for
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of (index_if_found_or_None, statistics)
    """
    stats = {'comparisons': 0, 'iterations': 0, 'time_taken': 0, 'algorithm': 'Interpolation Search'}
    start_time = time.time()
    
    left, right = 0, len(arr) - 1
    
    if verbose:
        print(f"Searching for {target} in sorted array: {arr}")
        print(f"Initial search range: [{left}, {right}]")
    
    while left <= right and target >= arr[left] and target <= arr[right]:
        stats['iterations'] += 1
        
        # If left and right are the same
        if left == right:
            stats['comparisons'] += 1
            if arr[left] == target:
                end_time = time.time()
                stats['time_taken'] = end_time - start_time
                
                if verbose:
                    print(f"Found {target} at index {left}")
                    print(f"Statistics: {stats}")
                
                return left, stats
            break
        
        # Calculate interpolated position
        # pos = left + [(target - arr[left]) / (arr[right] - arr[left])] * (right - left)
        pos = left + int(((target - arr[left]) * (right - left)) / (arr[right] - arr[left]))
        
        # Ensure pos is within bounds
        pos = max(left, min(pos, right))
        
        stats['comparisons'] += 1
        
        if verbose:
            print(f"Iteration {stats['iterations']}: left={left}, right={right}")
            print(f"Interpolated position: {pos}")
            print(f"Comparing arr[{pos}] = {arr[pos]} with target {target}")
        
        if arr[pos] == target:
            end_time = time.time()
            stats['time_taken'] = end_time - start_time
            
            if verbose:
                print(f"Found {target} at index {pos}")
                print(f"Statistics: {stats}")
            
            return pos, stats
        
        elif arr[pos] < target:
            left = pos + 1
            if verbose:
                print(f"Target is larger, searching right portion: [{left}, {right}]")
        else:
            right = pos - 1
            if verbose:
                print(f"Target is smaller, searching left portion: [{left}, {right}]")
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        print(f"{target} not found in the array")
        print(f"Statistics: {stats}")
    
    return None, stats

def interpolation_search_recursive(arr: List[int], target: int, left: int = None, right: int = None, 
                                  verbose: bool = False) -> Tuple[Optional[int], dict]:
    """
    Recursive implementation of interpolation search.
    
    Args:
        arr: Sorted list with uniformly distributed values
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
    if not hasattr(interpolation_search_recursive, 'stats'):
        interpolation_search_recursive.stats = {
            'comparisons': 0, 'iterations': 0, 'time_taken': 0, 
            'algorithm': 'Interpolation Search (Recursive)'
        }
        interpolation_search_recursive.start_time = time.time()
        if verbose:
            print(f"Recursively searching for {target} in sorted array: {arr}")
    
    interpolation_search_recursive.stats['iterations'] += 1
    
    # Base cases
    if left > right or target < arr[left] or target > arr[right]:
        end_time = time.time()
        interpolation_search_recursive.stats['time_taken'] = end_time - interpolation_search_recursive.start_time
        
        result_stats = interpolation_search_recursive.stats.copy()
        
        # Clean up for next call
        delattr(interpolation_search_recursive, 'stats')
        delattr(interpolation_search_recursive, 'start_time')
        
        if verbose:
            print(f"{target} not found in the array")
            print(f"Statistics: {result_stats}")
        
        return None, result_stats
    
    # If left and right are the same
    if left == right:
        interpolation_search_recursive.stats['comparisons'] += 1
        
        if arr[left] == target:
            end_time = time.time()
            interpolation_search_recursive.stats['time_taken'] = end_time - interpolation_search_recursive.start_time
            
            result_stats = interpolation_search_recursive.stats.copy()
            
            # Clean up for next call
            delattr(interpolation_search_recursive, 'stats')
            delattr(interpolation_search_recursive, 'start_time')
            
            if verbose:
                print(f"Found {target} at index {left}")
                print(f"Statistics: {result_stats}")
            
            return left, result_stats
        else:
            end_time = time.time()
            interpolation_search_recursive.stats['time_taken'] = end_time - interpolation_search_recursive.start_time
            
            result_stats = interpolation_search_recursive.stats.copy()
            
            # Clean up for next call
            delattr(interpolation_search_recursive, 'stats')
            delattr(interpolation_search_recursive, 'start_time')
            
            return None, result_stats
    
    # Calculate interpolated position
    pos = left + int(((target - arr[left]) * (right - left)) / (arr[right] - arr[left]))
    pos = max(left, min(pos, right))  # Ensure pos is within bounds
    
    interpolation_search_recursive.stats['comparisons'] += 1
    
    if verbose:
        print(f"Recursive iteration {interpolation_search_recursive.stats['iterations']}: "
              f"left={left}, right={right}")
        print(f"Interpolated position: {pos}")
        print(f"Comparing arr[{pos}] = {arr[pos]} with target {target}")
    
    if arr[pos] == target:
        end_time = time.time()
        interpolation_search_recursive.stats['time_taken'] = end_time - interpolation_search_recursive.start_time
        
        result_stats = interpolation_search_recursive.stats.copy()
        
        # Clean up for next call
        delattr(interpolation_search_recursive, 'stats')
        delattr(interpolation_search_recursive, 'start_time')
        
        if verbose:
            print(f"Found {target} at index {pos}")
            print(f"Statistics: {result_stats}")
        
        return pos, result_stats
    
    elif arr[pos] < target:
        if verbose:
            print(f"Target is larger, searching right portion: [{pos + 1}, {right}]")
        return interpolation_search_recursive(arr, target, pos + 1, right, verbose)
    else:
        if verbose:
            print(f"Target is smaller, searching left portion: [{left}, {pos - 1}]")
        return interpolation_search_recursive(arr, target, left, pos - 1, verbose)

def adaptive_interpolation_search(arr: List[int], target: int, verbose: bool = False) -> Tuple[Optional[int], dict]:
    """
    Adaptive interpolation search that falls back to binary search when interpolation is ineffective.
    
    Args:
        arr: Sorted list
        target: Element to search for
        verbose: If True, prints each step of searching
    
    Returns:
        Tuple of (index_if_found_or_None, statistics)
    """
    stats = {'comparisons': 0, 'iterations': 0, 'time_taken': 0, 'fallback_used': False, 
             'algorithm': 'Adaptive Interpolation Search'}
    start_time = time.time()
    
    left, right = 0, len(arr) - 1
    consecutive_bad_interpolations = 0
    max_bad_interpolations = 3  # Threshold to switch to binary search
    
    if verbose:
        print(f"Adaptive search for {target} in sorted array: {arr}")
        print(f"Initial search range: [{left}, {right}]")
    
    while left <= right and target >= arr[left] and target <= arr[right]:
        stats['iterations'] += 1
        
        if left == right:
            stats['comparisons'] += 1
            if arr[left] == target:
                end_time = time.time()
                stats['time_taken'] = end_time - start_time
                
                if verbose:
                    print(f"Found {target} at index {left}")
                    print(f"Statistics: {stats}")
                
                return left, stats
            break
        
        # Decide whether to use interpolation or binary search
        if consecutive_bad_interpolations >= max_bad_interpolations:
            # Use binary search
            pos = left + (right - left) // 2
            stats['fallback_used'] = True
            if verbose:
                print(f"Using binary search (fallback): pos = {pos}")
        else:
            # Use interpolation
            pos = left + int(((target - arr[left]) * (right - left)) / (arr[right] - arr[left]))
            pos = max(left, min(pos, right))
            if verbose:
                print(f"Using interpolation: pos = {pos}")
        
        stats['comparisons'] += 1
        
        if verbose:
            print(f"Iteration {stats['iterations']}: left={left}, right={right}, pos={pos}")
            print(f"Comparing arr[{pos}] = {arr[pos]} with target {target}")
        
        if arr[pos] == target:
            end_time = time.time()
            stats['time_taken'] = end_time - start_time
            
            if verbose:
                print(f"Found {target} at index {pos}")
                print(f"Statistics: {stats}")
            
            return pos, stats
        
        # Check if interpolation was effective
        old_range = right - left
        
        if arr[pos] < target:
            left = pos + 1
            if verbose:
                print(f"Target is larger, searching right portion: [{left}, {right}]")
        else:
            right = pos - 1
            if verbose:
                print(f"Target is smaller, searching left portion: [{left}, {right}]")
        
        new_range = right - left
        
        # If the range didn't reduce significantly, count as bad interpolation
        if new_range > old_range * 0.7:  # Less than 30% reduction
            consecutive_bad_interpolations += 1
            if verbose:
                print(f"Poor interpolation detected ({consecutive_bad_interpolations}/{max_bad_interpolations})")
        else:
            consecutive_bad_interpolations = 0  # Reset counter
    
    end_time = time.time()
    stats['time_taken'] = end_time - start_time
    
    if verbose:
        print(f"{target} not found in the array")
        print(f"Statistics: {stats}")
    
    return None, stats

def analyze_complexity():
    """
    Analyzes the performance of interpolation search under different data distributions.
    """
    import random
    import matplotlib.pyplot as plt
    import numpy as np
    
    sizes = [100, 500, 1000, 2000, 5000, 10000]
    
    # Different data distributions
    distributions = {
        'Uniform': lambda size: sorted([i for i in range(1, size + 1)]),
        'Linear Growth': lambda size: sorted([i * 2 for i in range(1, size + 1)]),
        'Quadratic Growth': lambda size: sorted([i * i for i in range(1, int(size**0.5) + 1)])[:size],
        'Random Uniform': lambda size: sorted([random.randint(1, 1000) for _ in range(size)])
    }
    
    results = {dist: {'times': [], 'comparisons': [], 'iterations': []} for dist in distributions}
    
    print("Interpolation Search Complexity Analysis")
    print("=" * 60)
    
    for dist_name, generator in distributions.items():
        print(f"\n{dist_name} Distribution:")
        print("-" * 40)
        
        for size in sizes:
            arr = generator(size)
            if len(arr) < size:  # Handle quadratic case
                arr.extend([arr[-1] + i for i in range(1, size - len(arr) + 1)])
            
            # Search for a random element in the array
            target = random.choice(arr)
            
            # Perform interpolation search
            _, stats = interpolation_search(arr, target)
            results[dist_name]['times'].append(stats['time_taken'])
            results[dist_name]['comparisons'].append(stats['comparisons'])
            results[dist_name]['iterations'].append(stats['iterations'])
            
            print(f"Size: {size:5d} | Time: {stats['time_taken']:.6f}s | "
                  f"Comparisons: {stats['comparisons']:2d} | Iterations: {stats['iterations']:2d}")
    
    # Compare with binary search
    print("\nComparison with Binary Search (Uniform Distribution):")
    print("-" * 50)
    
    from binary_search import binary_search
    
    comparison_results = {'Interpolation': [], 'Binary': [], 'Adaptive': []}
    
    for size in sizes:
        arr = sorted([i for i in range(1, size + 1)])
        target = random.choice(arr)
        
        _, interp_stats = interpolation_search(arr, target)
        _, binary_stats = binary_search(arr, target)
        _, adaptive_stats = adaptive_interpolation_search(arr, target)
        
        comparison_results['Interpolation'].append(interp_stats['comparisons'])
        comparison_results['Binary'].append(binary_stats['comparisons'])
        comparison_results['Adaptive'].append(adaptive_stats['comparisons'])
        
        print(f"Size: {size:5d} | Interpolation: {interp_stats['comparisons']:2d} | "
              f"Binary: {binary_stats['comparisons']:2d} | Adaptive: {adaptive_stats['comparisons']:2d}")
    
    # Plot results
    plt.figure(figsize=(15, 10))
    
    # Distribution comparison
    plt.subplot(2, 2, 1)
    for dist in distributions:
        plt.plot(sizes, results[dist]['comparisons'], 'o-', label=dist)
    plt.xlabel('Input Size')
    plt.ylabel('Number of Comparisons')
    plt.title('Interpolation Search - Different Distributions')
    plt.legend()
    plt.grid(True)
    
    # Algorithm comparison
    plt.subplot(2, 2, 2)
    for alg in comparison_results:
        plt.plot(sizes, comparison_results[alg], 'o-', label=alg)
    plt.xlabel('Input Size')
    plt.ylabel('Number of Comparisons')
    plt.title('Search Algorithm Comparison')
    plt.legend()
    plt.grid(True)
    
    # Time complexity
    plt.subplot(2, 2, 3)
    for dist in distributions:
        plt.plot(sizes, results[dist]['times'], 'o-', label=dist)
    plt.xlabel('Input Size')
    plt.ylabel('Time (seconds)')
    plt.title('Time Complexity by Distribution')
    plt.legend()
    plt.grid(True)
    
    # Theoretical complexity
    plt.subplot(2, 2, 4)
    theoretical_log_log = [np.log2(np.log2(s)) if s > 1 else 0 for s in sizes]
    theoretical_log = [np.log2(s) for s in sizes]
    
    plt.plot(sizes, results['Uniform']['comparisons'], 'bo-', label='Interpolation (Uniform)')
    plt.plot(sizes, theoretical_log_log, 'r--', label='O(log log n)')
    plt.plot(sizes, theoretical_log, 'g--', label='O(log n)')
    plt.xlabel('Input Size')
    plt.ylabel('Comparisons')
    plt.title('Theoretical vs Actual Complexity')
    plt.legend()
    plt.grid(True)
    
    plt.tight_layout()
    plt.savefig('interpolation_search_analysis.png')
    plt.show()

if __name__ == "__main__":
    # Example usage
    test_cases = [
        # Uniform distribution (ideal for interpolation search)
        (list(range(1, 21)), 15),                      # Found in uniform data
        (list(range(10, 101, 10)), 50),               # Found in uniform steps
        ([1, 3, 5, 7, 9, 11, 13, 15, 17, 19], 12),   # Not found
        ([2, 4, 8, 16, 32, 64, 128, 256], 64),       # Exponential growth
        ([1, 4, 9, 16, 25, 36, 49, 64, 81, 100], 25), # Quadratic growth
        ([42], 42),                                    # Single element
        ([], 5)                                        # Empty array
    ]
    
    print("INTERPOLATION SEARCH DEMONSTRATION")
    print("=" * 50)
    
    for i, (arr, target) in enumerate(test_cases, 1):
        print(f"\nTest Case {i}: Array: {arr}, Target: {target}")
        
        if not arr:  # Skip empty array for detailed demonstration
            result, stats = interpolation_search(arr, target)
            print(f"Result: Index {result}")
            continue
        
        # Standard interpolation search
        result, stats = interpolation_search(arr, target, verbose=True)
        print(f"Iterative Result: Index {result}")
        
        # Test adaptive version for non-uniform data
        if i >= 4:  # Test adaptive on non-uniform distributions
            adaptive_result, adaptive_stats = adaptive_interpolation_search(arr, target, verbose=False)
            print(f"Adaptive Result: Index {adaptive_result}")
            print(f"Fallback used: {adaptive_stats['fallback_used']}")
        
        print("-" * 30)
    
    # Performance comparison
    print("\nPerformance Comparison (Uniform Array of 10000 elements):")
    
    # Create uniform distribution
    large_arr = list(range(1, 10001))
    target = 5000  # Middle element
    
    _, interp_stats = interpolation_search(large_arr, target)
    _, recursive_stats = interpolation_search_recursive(large_arr, target)
    _, adaptive_stats = adaptive_interpolation_search(large_arr, target)
    
    print(f"Iterative Interpolation: {interp_stats['comparisons']} comparisons, {interp_stats['time_taken']:.6f}s")
    print(f"Recursive Interpolation: {recursive_stats['comparisons']} comparisons, {recursive_stats['time_taken']:.6f}s")
    print(f"Adaptive Interpolation: {adaptive_stats['comparisons']} comparisons, {adaptive_stats['time_taken']:.6f}s")
    
    # Compare with binary search
    from binary_search import binary_search
    _, binary_stats = binary_search(large_arr, target)
    print(f"Binary Search (reference): {binary_stats['comparisons']} comparisons, {binary_stats['time_taken']:.6f}s")
    
    print("\nNote: Interpolation search works best with uniformly distributed data.")
    print("For non-uniform data, it may perform worse than binary search.")
