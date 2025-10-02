"""
Knapsack Problem Implementations
0/1 Knapsack and Unbounded Knapsack with various optimizations.
"""

from typing import List, Tuple, Dict, Optional
import time

class KnapsackSolver:
    """Comprehensive knapsack problem solver with multiple approaches."""
    
    def __init__(self):
        self.memo = {}
    
    def knapsack_01_recursive(self, weights: List[int], values: List[int], 
                             capacity: int, n: Optional[int] = None) -> int:
        """
        0/1 Knapsack using naive recursion.
        
        Time Complexity: O(2^n)
        Space Complexity: O(n) - recursion stack
        
        Args:
            weights: List of item weights
            values: List of item values
            capacity: Knapsack capacity
            n: Number of items to consider (default: all items)
        
        Returns:
            Maximum value that can be obtained
        """
        if n is None:
            n = len(weights)
        
        # Base case
        if n == 0 or capacity == 0:
            return 0
        
        # If weight of nth item is more than capacity, it cannot be included
        if weights[n - 1] > capacity:
            return self.knapsack_01_recursive(weights, values, capacity, n - 1)
        
        # Return maximum of two cases:
        # 1. nth item included
        # 2. nth item not included
        include = values[n - 1] + self.knapsack_01_recursive(weights, values, 
                                                           capacity - weights[n - 1], n - 1)
        exclude = self.knapsack_01_recursive(weights, values, capacity, n - 1)
        
        return max(include, exclude)
    
    def knapsack_01_memoized(self, weights: List[int], values: List[int], 
                           capacity: int, n: Optional[int] = None, 
                           memo: Optional[Dict] = None) -> int:
        """
        0/1 Knapsack using memoization (top-down DP).
        
        Time Complexity: O(n * capacity)
        Space Complexity: O(n * capacity)
        
        Args:
            weights: List of item weights
            values: List of item values
            capacity: Knapsack capacity
            n: Number of items to consider
            memo: Memoization dictionary
        
        Returns:
            Maximum value that can be obtained
        """
        if n is None:
            n = len(weights)
        
        if memo is None:
            memo = {}
        
        # Base case
        if n == 0 or capacity == 0:
            return 0
        
        # Check if already computed
        if (n, capacity) in memo:
            return memo[(n, capacity)]
        
        # If weight of nth item is more than capacity
        if weights[n - 1] > capacity:
            result = self.knapsack_01_memoized(weights, values, capacity, n - 1, memo)
        else:
            # Maximum of including or excluding nth item
            include = values[n - 1] + self.knapsack_01_memoized(weights, values, 
                                                              capacity - weights[n - 1], n - 1, memo)
            exclude = self.knapsack_01_memoized(weights, values, capacity, n - 1, memo)
            result = max(include, exclude)
        
        memo[(n, capacity)] = result
        return result
    
    def knapsack_01_dp(self, weights: List[int], values: List[int], capacity: int) -> Tuple[int, List[int]]:
        """
        0/1 Knapsack using dynamic programming (bottom-up).
        
        Time Complexity: O(n * capacity)
        Space Complexity: O(n * capacity)
        
        Args:
            weights: List of item weights
            values: List of item values
            capacity: Knapsack capacity
        
        Returns:
            Tuple of (maximum value, list of selected items)
        """
        n = len(weights)
        
        # Create DP table
        dp = [[0] * (capacity + 1) for _ in range(n + 1)]
        
        # Build table dp[][] in bottom-up manner
        for i in range(1, n + 1):
            for w in range(1, capacity + 1):
                # If current item's weight is more than capacity
                if weights[i - 1] > w:
                    dp[i][w] = dp[i - 1][w]
                else:
                    # Maximum of including or excluding current item
                    include = values[i - 1] + dp[i - 1][w - weights[i - 1]]
                    exclude = dp[i - 1][w]
                    dp[i][w] = max(include, exclude)
        
        # Backtrack to find selected items
        selected_items = []
        w = capacity
        for i in range(n, 0, -1):
            if dp[i][w] != dp[i - 1][w]:
                selected_items.append(i - 1)  # Item index
                w -= weights[i - 1]
        
        selected_items.reverse()
        return dp[n][capacity], selected_items
    
    def knapsack_01_optimized(self, weights: List[int], values: List[int], capacity: int) -> int:
        """
        0/1 Knapsack with space optimization.
        
        Time Complexity: O(n * capacity)
        Space Complexity: O(capacity)
        
        Args:
            weights: List of item weights
            values: List of item values
            capacity: Knapsack capacity
        
        Returns:
            Maximum value that can be obtained
        """
        n = len(weights)
        
        # Use only 1D array
        dp = [0] * (capacity + 1)
        
        for i in range(n):
            # Traverse from right to left to avoid using updated values
            for w in range(capacity, weights[i] - 1, -1):
                dp[w] = max(dp[w], dp[w - weights[i]] + values[i])
        
        return dp[capacity]
    
    def unbounded_knapsack(self, weights: List[int], values: List[int], capacity: int) -> Tuple[int, List[int]]:
        """
        Unbounded Knapsack (items can be used multiple times).
        
        Time Complexity: O(n * capacity)
        Space Complexity: O(capacity)
        
        Args:
            weights: List of item weights
            values: List of item values
            capacity: Knapsack capacity
        
        Returns:
            Tuple of (maximum value, count of each item used)
        """
        n = len(weights)
        
        # DP array to store maximum value for each capacity
        dp = [0] * (capacity + 1)
        
        # Array to track which item was used to achieve maximum value
        item_used = [-1] * (capacity + 1)
        
        # Fill dp array
        for w in range(1, capacity + 1):
            for i in range(n):
                if weights[i] <= w:
                    new_value = dp[w - weights[i]] + values[i]
                    if new_value > dp[w]:
                        dp[w] = new_value
                        item_used[w] = i
        
        # Backtrack to find items used
        item_count = [0] * n
        w = capacity
        while w > 0 and item_used[w] != -1:
            item_idx = item_used[w]
            item_count[item_idx] += 1
            w -= weights[item_idx]
        
        return dp[capacity], item_count
    
    def fractional_knapsack(self, weights: List[int], values: List[int], capacity: int) -> Tuple[float, List[float]]:
        """
        Fractional Knapsack (greedy approach).
        
        Time Complexity: O(n log n)
        Space Complexity: O(n)
        
        Args:
            weights: List of item weights
            values: List of item values
            capacity: Knapsack capacity
        
        Returns:
            Tuple of (maximum value, fraction of each item taken)
        """
        n = len(weights)
        
        # Calculate value-to-weight ratio for each item
        items = [(values[i] / weights[i], i) for i in range(n)]
        items.sort(reverse=True)  # Sort by ratio in descending order
        
        total_value = 0.0
        fractions = [0.0] * n
        remaining_capacity = capacity
        
        for ratio, idx in items:
            if remaining_capacity >= weights[idx]:
                # Take full item
                fractions[idx] = 1.0
                total_value += values[idx]
                remaining_capacity -= weights[idx]
            elif remaining_capacity > 0:
                # Take fraction of item
                fraction = remaining_capacity / weights[idx]
                fractions[idx] = fraction
                total_value += values[idx] * fraction
                remaining_capacity = 0
                break
        
        return total_value, fractions
    
    def bounded_knapsack(self, weights: List[int], values: List[int], 
                        quantities: List[int], capacity: int) -> Tuple[int, List[int]]:
        """
        Bounded Knapsack (limited quantity of each item).
        
        Time Complexity: O(capacity * sum(quantities))
        Space Complexity: O(capacity)
        
        Args:
            weights: List of item weights
            values: List of item values
            quantities: List of available quantities for each item
            capacity: Knapsack capacity
        
        Returns:
            Tuple of (maximum value, count of each item used)
        """
        n = len(weights)
        
        # Convert to 0/1 knapsack by expanding items
        expanded_weights = []
        expanded_values = []
        item_mapping = []  # Maps expanded item to original item
        
        for i in range(n):
            for _ in range(quantities[i]):
                expanded_weights.append(weights[i])
                expanded_values.append(values[i])
                item_mapping.append(i)
        
        # Solve as 0/1 knapsack
        max_value, selected_expanded = self.knapsack_01_dp(expanded_weights, expanded_values, capacity)
        
        # Convert back to original item counts
        item_count = [0] * n
        for expanded_idx in selected_expanded:
            original_idx = item_mapping[expanded_idx]
            item_count[original_idx] += 1
        
        return max_value, item_count

def analyze_knapsack_performance():
    """Analyze performance of different knapsack algorithms."""
    import random
    
    print("KNAPSACK PERFORMANCE ANALYSIS")
    print("=" * 40)
    
    solver = KnapsackSolver()
    
    # Test cases with increasing complexity
    test_cases = [
        (10, 50),   # 10 items, capacity 50
        (15, 100),  # 15 items, capacity 100
        (20, 200),  # 20 items, capacity 200
    ]
    
    for n_items, capacity in test_cases:
        print(f"\nTesting with {n_items} items, capacity {capacity}:")
        
        # Generate random items
        weights = [random.randint(1, 20) for _ in range(n_items)]
        values = [random.randint(1, 50) for _ in range(n_items)]
        
        # Test different approaches
        approaches = [
            ("DP (Bottom-up)", lambda: solver.knapsack_01_dp(weights, values, capacity)),
            ("Memoized", lambda: solver.knapsack_01_memoized(weights, values, capacity)),
            ("Space Optimized", lambda: solver.knapsack_01_optimized(weights, values, capacity)),
        ]
        
        # Only test recursive approach for small cases (too slow otherwise)
        if n_items <= 15:
            approaches.insert(0, ("Recursive", lambda: solver.knapsack_01_recursive(weights, values, capacity)))
        
        for name, func in approaches:
            start_time = time.time()
            result = func()
            end_time = time.time()
            
            max_value = result if isinstance(result, int) else result[0]
            print(f"  {name:15}: {end_time - start_time:.4f}s (value: {max_value})")

if __name__ == "__main__":
    print("KNAPSACK PROBLEM DEMONSTRATION")
    print("=" * 50)
    
    solver = KnapsackSolver()
    
    # Sample data
    weights = [10, 20, 30]
    values = [60, 100, 120]
    capacity = 50
    
    print(f"Items: weights = {weights}, values = {values}")
    print(f"Knapsack capacity: {capacity}")
    
    # 0/1 Knapsack Demonstrations
    print("\n1. 0/1 KNAPSACK PROBLEM")
    print("-" * 25)
    
    # Recursive approach (only for small inputs)
    print("Recursive approach:")
    start_time = time.time()
    max_value_recursive = solver.knapsack_01_recursive(weights, values, capacity)
    recursive_time = time.time() - start_time
    print(f"Maximum value: {max_value_recursive}")
    print(f"Time taken: {recursive_time:.6f} seconds")
    
    # Memoized approach
    print("\nMemoized approach:")
    start_time = time.time()
    max_value_memo = solver.knapsack_01_memoized(weights, values, capacity)
    memo_time = time.time() - start_time
    print(f"Maximum value: {max_value_memo}")
    print(f"Time taken: {memo_time:.6f} seconds")
    
    # Dynamic Programming approach
    print("\nDynamic Programming approach:")
    start_time = time.time()
    max_value_dp, selected_items = solver.knapsack_01_dp(weights, values, capacity)
    dp_time = time.time() - start_time
    print(f"Maximum value: {max_value_dp}")
    print(f"Selected items (indices): {selected_items}")
    print(f"Selected weights: {[weights[i] for i in selected_items]}")
    print(f"Selected values: {[values[i] for i in selected_items]}")
    print(f"Time taken: {dp_time:.6f} seconds")
    
    # Space optimized approach
    print("\nSpace Optimized approach:")
    start_time = time.time()
    max_value_opt = solver.knapsack_01_optimized(weights, values, capacity)
    opt_time = time.time() - start_time
    print(f"Maximum value: {max_value_opt}")
    print(f"Time taken: {opt_time:.6f} seconds")
    
    # Unbounded Knapsack
    print("\n2. UNBOUNDED KNAPSACK PROBLEM")
    print("-" * 30)
    
    max_value_unbounded, item_counts = solver.unbounded_knapsack(weights, values, capacity)
    print(f"Maximum value: {max_value_unbounded}")
    print(f"Item counts: {item_counts}")
    
    total_weight = sum(weights[i] * item_counts[i] for i in range(len(weights)))
    total_value = sum(values[i] * item_counts[i] for i in range(len(values)))
    print(f"Total weight used: {total_weight}/{capacity}")
    print(f"Total value: {total_value}")
    
    # Fractional Knapsack
    print("\n3. FRACTIONAL KNAPSACK PROBLEM")
    print("-" * 30)
    
    max_value_fractional, fractions = solver.fractional_knapsack(weights, values, capacity)
    print(f"Maximum value: {max_value_fractional:.2f}")
    print(f"Item fractions: {[f'{f:.2f}' for f in fractions]}")
    
    total_weight_frac = sum(weights[i] * fractions[i] for i in range(len(weights)))
    print(f"Total weight used: {total_weight_frac:.2f}/{capacity}")
    
    # Bounded Knapsack
    print("\n4. BOUNDED KNAPSACK PROBLEM")
    print("-" * 30)
    
    quantities = [3, 2, 1]  # Available quantities for each item
    print(f"Available quantities: {quantities}")
    
    max_value_bounded, bounded_counts = solver.bounded_knapsack(weights, values, quantities, capacity)
    print(f"Maximum value: {max_value_bounded}")
    print(f"Items used: {bounded_counts}")
    
    # Larger example
    print("\n5. LARGER EXAMPLE")
    print("-" * 20)
    
    # Generate larger dataset
    import random
    random.seed(42)  # For reproducible results
    
    large_weights = [random.randint(1, 25) for _ in range(10)]
    large_values = [random.randint(10, 100) for _ in range(10)]
    large_capacity = 100
    
    print(f"10 items with capacity {large_capacity}")
    print(f"Weights: {large_weights}")
    print(f"Values:  {large_values}")
    
    # Compare different approaches
    approaches = [
        ("0/1 DP", solver.knapsack_01_dp),
        ("0/1 Optimized", solver.knapsack_01_optimized),
        ("Unbounded", solver.unbounded_knapsack),
        ("Fractional", solver.fractional_knapsack),
    ]
    
    print("\nResults comparison:")
    for name, func in approaches:
        start_time = time.time()
        if name == "0/1 Optimized":
            result = func(large_weights, large_values, large_capacity)
            max_val = result
            items_info = "N/A (optimized)"
        else:
            result = func(large_weights, large_values, large_capacity)
            max_val = result[0] if isinstance(result, tuple) else result
            items_info = f"{len([x for x in result[1] if x > 0])} items" if isinstance(result, tuple) else "N/A"
        
        end_time = time.time()
        print(f"  {name:15}: Value = {max_val:6.1f}, Time = {end_time - start_time:.4f}s, {items_info}")
    
    # Performance analysis
    print("\n6. PERFORMANCE ANALYSIS")
    print("-" * 25)
    analyze_knapsack_performance()
    
    print("\nKnapsack problem demonstration completed!")
