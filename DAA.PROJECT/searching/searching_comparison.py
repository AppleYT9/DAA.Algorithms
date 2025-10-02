"""
Searching Algorithms Comparison
Compares performance of different searching algorithms across various scenarios.
"""

import time
import random
import matplotlib.pyplot as plt
import pandas as pd
from typing import List, Dict, Tuple
from linear_search import linear_search, linear_search_all_occurrences, linear_search_with_sentinel
from binary_search import binary_search, binary_search_recursive, binary_search_leftmost, binary_search_rightmost
from interpolation_search import interpolation_search, adaptive_interpolation_search

class SearchingComparator:
    """Class to compare different searching algorithms."""
    
    def __init__(self):
        # Algorithms that work on any array
        self.unsorted_algorithms = {
            'Linear Search': linear_search,
            'Linear Search (Sentinel)': linear_search_with_sentinel,
        }
        
        # Algorithms that require sorted arrays
        self.sorted_algorithms = {
            'Binary Search': binary_search,
            'Binary Search (Recursive)': binary_search_recursive,
            'Interpolation Search': interpolation_search,
            'Adaptive Interpolation': adaptive_interpolation_search,
        }
        
        self.all_algorithms = {**self.unsorted_algorithms, **self.sorted_algorithms}
        
        self.data_types = {
            'Random Unsorted': self._generate_random_unsorted,
            'Random Sorted': self._generate_random_sorted,
            'Uniform Sequential': self._generate_uniform_sequential,
            'Sparse Sequential': self._generate_sparse_sequential,
            'Clustered Data': self._generate_clustered_data,
            'Nearly Sorted': self._generate_nearly_sorted
        }
    
    def _generate_random_unsorted(self, size: int) -> List[int]:
        """Generate random unsorted array."""
        return [random.randint(1, 1000) for _ in range(size)]
    
    def _generate_random_sorted(self, size: int) -> List[int]:
        """Generate random sorted array."""
        return sorted([random.randint(1, 1000) for _ in range(size)])
    
    def _generate_uniform_sequential(self, size: int) -> List[int]:
        """Generate uniformly distributed sequential data (ideal for interpolation)."""
        return list(range(1, size + 1))
    
    def _generate_sparse_sequential(self, size: int) -> List[int]:
        """Generate sparse sequential data with gaps."""
        return [i * 10 for i in range(1, size + 1)]
    
    def _generate_clustered_data(self, size: int) -> List[int]:
        """Generate data with clusters (challenging for interpolation)."""
        data = []
        cluster_size = size // 5
        for i in range(5):
            base = i * 200
            cluster = [base + j for j in range(cluster_size)]
            data.extend(cluster)
        
        # Fill remaining elements
        while len(data) < size:
            data.append(data[-1] + 1)
        
        return sorted(data)
    
    def _generate_nearly_sorted(self, size: int) -> List[int]:
        """Generate nearly sorted array with few out-of-place elements."""
        arr = list(range(1, size + 1))
        # Swap 5% of elements randomly
        for _ in range(size // 20):
            i, j = random.randint(0, size - 1), random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    
    def compare_on_data_type(self, data_type: str, size: int, search_scenarios: List[str] = None, 
                           verbose: bool = False) -> pd.DataFrame:
        """
        Compare algorithms on a specific data type.
        
        Args:
            data_type: Type of data to generate
            size: Size of the array
            search_scenarios: List of search scenarios to test
            verbose: Print detailed results
        
        Returns:
            DataFrame with comparison results
        """
        if data_type not in self.data_types:
            raise ValueError(f"Unknown data type: {data_type}")
        
        if search_scenarios is None:
            search_scenarios = ['First Element', 'Middle Element', 'Last Element', 'Random Element', 'Not Found']
        
        # Generate test data
        test_data = self.data_types[data_type](size)
        is_sorted = data_type in ['Random Sorted', 'Uniform Sequential', 'Sparse Sequential', 
                                 'Clustered Data', 'Nearly Sorted']
        
        results = []
        
        if verbose:
            print(f"\nComparing algorithms on {data_type} data (size {size})")
            print(f"Data sample: {test_data[:10]}{'...' if len(test_data) > 10 else ''}")
            print("=" * 70)
        
        for scenario in search_scenarios:
            # Determine target based on scenario
            if scenario == 'First Element' and test_data:
                target = test_data[0]
            elif scenario == 'Middle Element' and test_data:
                target = test_data[len(test_data) // 2]
            elif scenario == 'Last Element' and test_data:
                target = test_data[-1]
            elif scenario == 'Random Element' and test_data:
                target = random.choice(test_data)
            elif scenario == 'Not Found':
                target = max(test_data) + 1 if test_data else 999
            else:
                continue
            
            if verbose:
                print(f"\nScenario: {scenario} (Target: {target})")
                print("-" * 50)
            
            # Test appropriate algorithms based on data sorting
            algorithms_to_test = self.unsorted_algorithms.copy()
            if is_sorted:
                algorithms_to_test.update(self.sorted_algorithms)
            
            for alg_name, alg_func in algorithms_to_test.items():
                try:
                    # Run the algorithm
                    result, stats = alg_func(test_data.copy(), target)
                    
                    result_record = {
                        'Data Type': data_type,
                        'Size': size,
                        'Scenario': scenario,
                        'Algorithm': alg_name,
                        'Target': target,
                        'Found': result is not None,
                        'Index': result,
                        'Time (s)': stats['time_taken'],
                        'Comparisons': stats.get('comparisons', 0),
                        'Iterations': stats.get('iterations', 0)
                    }
                    
                    results.append(result_record)
                    
                    if verbose:
                        print(f"{alg_name:25} | Found: {result is not None:5} | "
                              f"Time: {stats['time_taken']:.6f}s | "
                              f"Comparisons: {stats.get('comparisons', 0):4d}")
                
                except Exception as e:
                    if verbose:
                        print(f"{alg_name:25} | ERROR: {str(e)}")
        
        return pd.DataFrame(results)
    
    def comprehensive_comparison(self, sizes: List[int] = None, data_types: List[str] = None) -> pd.DataFrame:
        """
        Run comprehensive comparison across multiple sizes and data types.
        
        Args:
            sizes: List of array sizes to test
            data_types: List of data types to test
        
        Returns:
            DataFrame with all results
        """
        if sizes is None:
            sizes = [100, 500, 1000, 5000]
        
        if data_types is None:
            data_types = ['Random Sorted', 'Uniform Sequential', 'Clustered Data']
        
        all_results = []
        
        print("COMPREHENSIVE SEARCHING ALGORITHM COMPARISON")
        print("=" * 70)
        
        for data_type in data_types:
            for size in sizes:
                df = self.compare_on_data_type(data_type, size, 
                                             search_scenarios=['Random Element'], 
                                             verbose=False)
                all_results.append(df)
                
                # Show progress
                if not df.empty:
                    fastest = df.loc[df['Time (s)'].idxmin()]
                    print(f"{data_type:20} | Size: {size:4d} | Fastest: {fastest['Algorithm']:25} | "
                          f"Time: {fastest['Time (s)']:.6f}s | Comparisons: {fastest['Comparisons']:4d}")
        
        return pd.concat(all_results, ignore_index=True)
    
    def analyze_best_case_worst_case(self, size: int = 10000) -> pd.DataFrame:
        """
        Analyze best case and worst case performance for each algorithm.
        
        Args:
            size: Size of test array
        
        Returns:
            DataFrame with best/worst case analysis
        """
        results = []
        
        # Test on uniform sequential data (best for interpolation)
        uniform_data = self.data_types['Uniform Sequential'](size)
        
        scenarios = {
            'Best Case': uniform_data[0],      # First element
            'Average Case': uniform_data[size // 2],  # Middle element
            'Worst Case (End)': uniform_data[-1],     # Last element
            'Worst Case (Not Found)': max(uniform_data) + 1  # Not found
        }
        
        print(f"\nBest/Worst Case Analysis (Uniform Sequential Data, Size: {size})")
        print("=" * 80)
        
        for scenario_name, target in scenarios.items():
            print(f"\n{scenario_name} (Target: {target}):")
            print("-" * 50)
            
            for alg_name, alg_func in self.sorted_algorithms.items():
                try:
                    result, stats = alg_func(uniform_data.copy(), target)
                    
                    result_record = {
                        'Scenario': scenario_name,
                        'Algorithm': alg_name,
                        'Found': result is not None,
                        'Time (s)': stats['time_taken'],
                        'Comparisons': stats.get('comparisons', 0),
                        'Iterations': stats.get('iterations', 0)
                    }
                    
                    results.append(result_record)
                    
                    print(f"{alg_name:25} | Time: {stats['time_taken']:.6f}s | "
                          f"Comparisons: {stats.get('comparisons', 0):4d}")
                
                except Exception as e:
                    print(f"{alg_name:25} | ERROR: {str(e)}")
        
        return pd.DataFrame(results)
    
    def plot_comparison(self, df: pd.DataFrame, metric: str = 'Comparisons'):
        """
        Plot comparison results.
        
        Args:
            df: DataFrame with comparison results
            metric: Metric to plot ('Comparisons', 'Time (s)', 'Iterations')
        """
        data_types = df['Data Type'].unique()
        fig, axes = plt.subplots(1, len(data_types), figsize=(6 * len(data_types), 6))
        
        if len(data_types) == 1:
            axes = [axes]
        
        for i, data_type in enumerate(data_types):
            data_subset = df[df['Data Type'] == data_type]
            
            # Group by algorithm and plot
            for algorithm in data_subset['Algorithm'].unique():
                alg_data = data_subset[data_subset['Algorithm'] == algorithm]
                if not alg_data.empty:
                    axes[i].plot(alg_data['Size'], alg_data[metric], 'o-', label=algorithm, linewidth=2)
            
            axes[i].set_title(f'{data_type}\n{metric}')
            axes[i].set_xlabel('Array Size')
            axes[i].set_ylabel(metric)
            axes[i].legend(bbox_to_anchor=(1.05, 1), loc='upper left')
            axes[i].grid(True, alpha=0.3)
            axes[i].set_yscale('log' if metric == 'Time (s)' else 'linear')
        
        plt.tight_layout()
        plt.savefig(f'searching_comparison_{metric.lower().replace(" ", "_").replace("(", "").replace(")", "")}.png', 
                    dpi=300, bbox_inches='tight')
        plt.show()
    
    def generate_summary_table(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Generate summary table with average performance metrics.
        
        Args:
            df: DataFrame with comparison results
        
        Returns:
            Summary DataFrame
        """
        # Group by algorithm and calculate statistics
        summary = df.groupby('Algorithm').agg({
            'Time (s)': ['mean', 'std', 'min', 'max'],
            'Comparisons': ['mean', 'std', 'min', 'max'],
            'Found': 'mean'  # Success rate
        }).round(6)
        
        # Flatten column names
        summary.columns = [f'{col[1]}_{col[0]}' if col[1] else col[0] for col in summary.columns]
        
        # Add rankings
        summary['Time_Rank'] = summary['mean_Time (s)'].rank()
        summary['Comparisons_Rank'] = summary['mean_Comparisons'].rank()
        
        return summary.sort_values('Comparisons_Rank')

def main():
    """Main function to run searching algorithm comparison."""
    comparator = SearchingComparator()
    
    # Detailed comparison on different data types
    print("DETAILED COMPARISON - Different Data Types")
    print("=" * 70)
    
    data_types_to_test = ['Uniform Sequential', 'Random Sorted', 'Clustered Data']
    
    for data_type in data_types_to_test:
        print(f"\n{data_type.upper()} DATA:")
        detailed_df = comparator.compare_on_data_type(data_type, 1000, verbose=True)
    
    # Comprehensive comparison
    print("\n\nCOMPREHENSIVE COMPARISON")
    print("=" * 70)
    
    comprehensive_df = comparator.comprehensive_comparison(
        sizes=[100, 500, 1000, 2000, 5000],
        data_types=['Random Sorted', 'Uniform Sequential', 'Clustered Data']
    )
    
    # Generate summary
    print("\nPERFORMANCE SUMMARY")
    print("=" * 70)
    summary = comparator.generate_summary_table(comprehensive_df)
    print(summary[['mean_Time (s)', 'mean_Comparisons', 'Time_Rank', 'Comparisons_Rank']].to_string())
    
    # Best/Worst case analysis
    best_worst_df = comparator.analyze_best_case_worst_case(10000)
    
    # Plot comparisons
    print("\nGenerating comparison plots...")
    comparator.plot_comparison(comprehensive_df, 'Comparisons')
    comparator.plot_comparison(comprehensive_df, 'Time (s)')
    
    # Save results
    comprehensive_df.to_csv('searching_comparison_results.csv', index=False)
    summary.to_csv('searching_summary.csv')
    best_worst_df.to_csv('searching_best_worst_case.csv', index=False)
    
    print("\nCOMPARISON COMPLETE!")
    print("=" * 70)
    print("Key Findings:")
    print("• Linear Search: O(n) complexity, works on any array")
    print("• Binary Search: O(log n) complexity, requires sorted array")
    print("• Interpolation Search: O(log log n) for uniform data, can degrade to O(n)")
    print("• Best choice depends on data characteristics and sorting requirements")
    print("\nRecommendations:")
    print("• Use Linear Search for small unsorted arrays")
    print("• Use Binary Search for large sorted arrays")
    print("• Use Interpolation Search for large uniformly distributed sorted arrays")
    print("• Consider sorting cost when choosing between linear and binary search")

if __name__ == "__main__":
    main()
