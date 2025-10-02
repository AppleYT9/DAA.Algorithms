"""
Sorting Algorithms Comparison
Compares performance of different sorting algorithms across various scenarios.
"""

import time
import random
import matplotlib.pyplot as plt
import pandas as pd
from typing import List, Dict, Callable, Tuple
from bubble_sort import bubble_sort, bubble_sort_optimized
from merge_sort import merge_sort, merge_sort_iterative
from quick_sort import quick_sort, quick_sort_randomized, quick_sort_iterative
from heap_sort import heap_sort, heap_sort_iterative_heapify

class SortingComparator:
    """Class to compare different sorting algorithms."""
    
    def __init__(self):
        self.algorithms = {
            'Bubble Sort': bubble_sort,
            'Bubble Sort (Optimized)': bubble_sort_optimized,
            'Merge Sort': merge_sort,
            'Merge Sort (Iterative)': merge_sort_iterative,
            'Quick Sort': quick_sort,
            'Quick Sort (Randomized)': quick_sort_randomized,
            'Quick Sort (Iterative)': quick_sort_iterative,
            'Heap Sort': heap_sort,
            'Heap Sort (Iterative)': heap_sort_iterative_heapify
        }
        
        self.scenarios = {
            'Random': self._generate_random,
            'Sorted': self._generate_sorted,
            'Reverse Sorted': self._generate_reverse_sorted,
            'Nearly Sorted': self._generate_nearly_sorted,
            'Few Unique': self._generate_few_unique,
            'All Equal': self._generate_all_equal
        }
    
    def _generate_random(self, size: int) -> List[int]:
        """Generate random array."""
        return [random.randint(1, 1000) for _ in range(size)]
    
    def _generate_sorted(self, size: int) -> List[int]:
        """Generate already sorted array."""
        return list(range(1, size + 1))
    
    def _generate_reverse_sorted(self, size: int) -> List[int]:
        """Generate reverse sorted array."""
        return list(range(size, 0, -1))
    
    def _generate_nearly_sorted(self, size: int) -> List[int]:
        """Generate nearly sorted array with few out-of-place elements."""
        arr = list(range(1, size + 1))
        # Swap 10% of elements randomly
        for _ in range(size // 10):
            i, j = random.randint(0, size - 1), random.randint(0, size - 1)
            arr[i], arr[j] = arr[j], arr[i]
        return arr
    
    def _generate_few_unique(self, size: int) -> List[int]:
        """Generate array with few unique values."""
        unique_values = [1, 2, 3, 4, 5]
        return [random.choice(unique_values) for _ in range(size)]
    
    def _generate_all_equal(self, size: int) -> List[int]:
        """Generate array with all equal elements."""
        return [42] * size
    
    def compare_single_scenario(self, scenario: str, size: int, verbose: bool = False) -> pd.DataFrame:
        """
        Compare all algorithms on a single scenario.
        
        Args:
            scenario: Name of the scenario
            size: Size of the array
            verbose: Print detailed results
        
        Returns:
            DataFrame with comparison results
        """
        if scenario not in self.scenarios:
            raise ValueError(f"Unknown scenario: {scenario}")
        
        # Generate test data
        test_data = self.scenarios[scenario](size)
        results = []
        
        if verbose:
            print(f"\nComparing algorithms on {scenario} array of size {size}")
            print("=" * 60)
        
        for alg_name, alg_func in self.algorithms.items():
            try:
                # Run the algorithm
                _, stats = alg_func(test_data.copy())
                
                result = {
                    'Algorithm': alg_name,
                    'Scenario': scenario,
                    'Size': size,
                    'Time (s)': stats['time_taken'],
                    'Comparisons': stats.get('comparisons', 0),
                    'Swaps': stats.get('swaps', 0),
                    'Memory': 'O(1)' if 'Bubble' in alg_name or 'Heap' in alg_name or 'Quick' in alg_name else 'O(n)'
                }
                
                results.append(result)
                
                if verbose:
                    print(f"{alg_name:25} | Time: {stats['time_taken']:.6f}s | "
                          f"Comparisons: {stats.get('comparisons', 0):8d} | "
                          f"Swaps: {stats.get('swaps', 0):6d}")
            
            except Exception as e:
                if verbose:
                    print(f"{alg_name:25} | ERROR: {str(e)}")
        
        return pd.DataFrame(results)
    
    def comprehensive_comparison(self, sizes: List[int] = None, scenarios: List[str] = None) -> pd.DataFrame:
        """
        Run comprehensive comparison across multiple sizes and scenarios.
        
        Args:
            sizes: List of array sizes to test
            scenarios: List of scenarios to test
        
        Returns:
            DataFrame with all results
        """
        if sizes is None:
            sizes = [100, 500, 1000, 2000]
        
        if scenarios is None:
            scenarios = list(self.scenarios.keys())
        
        all_results = []
        
        print("COMPREHENSIVE SORTING ALGORITHM COMPARISON")
        print("=" * 70)
        
        for scenario in scenarios:
            for size in sizes:
                df = self.compare_single_scenario(scenario, size, verbose=False)
                all_results.append(df)
                
                # Show progress
                fastest = df.loc[df['Time (s)'].idxmin()]
                print(f"{scenario:15} | Size: {size:4d} | Fastest: {fastest['Algorithm']:20} | "
                      f"Time: {fastest['Time (s)']:.6f}s")
        
        return pd.concat(all_results, ignore_index=True)
    
    def plot_comparison(self, df: pd.DataFrame, metric: str = 'Time (s)'):
        """
        Plot comparison results.
        
        Args:
            df: DataFrame with comparison results
            metric: Metric to plot ('Time (s)', 'Comparisons', 'Swaps')
        """
        scenarios = df['Scenario'].unique()
        fig, axes = plt.subplots(2, 3, figsize=(18, 12))
        axes = axes.flatten()
        
        for i, scenario in enumerate(scenarios):
            if i >= len(axes):
                break
                
            scenario_data = df[df['Scenario'] == scenario]
            
            # Group by algorithm and plot
            for algorithm in scenario_data['Algorithm'].unique():
                alg_data = scenario_data[scenario_data['Algorithm'] == algorithm]
                axes[i].plot(alg_data['Size'], alg_data[metric], 'o-', label=algorithm, linewidth=2)
            
            axes[i].set_title(f'{scenario} - {metric}')
            axes[i].set_xlabel('Array Size')
            axes[i].set_ylabel(metric)
            axes[i].legend(bbox_to_anchor=(1.05, 1), loc='upper left')
            axes[i].grid(True, alpha=0.3)
            axes[i].set_yscale('log' if metric == 'Time (s)' else 'linear')
        
        # Remove empty subplots
        for i in range(len(scenarios), len(axes)):
            fig.delaxes(axes[i])
        
        plt.tight_layout()
        plt.savefig(f'sorting_comparison_{metric.lower().replace(" ", "_").replace("(", "").replace(")", "")}.png', 
                    dpi=300, bbox_inches='tight')
        plt.show()
    
    def generate_summary_table(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Generate summary table with average performance across all scenarios.
        
        Args:
            df: DataFrame with comparison results
        
        Returns:
            Summary DataFrame
        """
        summary = df.groupby('Algorithm').agg({
            'Time (s)': ['mean', 'std', 'min', 'max'],
            'Comparisons': ['mean', 'std'],
            'Swaps': ['mean', 'std']
        }).round(6)
        
        # Flatten column names
        summary.columns = [f'{col[1]}_{col[0]}' if col[1] else col[0] for col in summary.columns]
        
        # Add rankings
        summary['Time_Rank'] = summary['mean_Time (s)'].rank()
        summary['Comparisons_Rank'] = summary['mean_Comparisons'].rank()
        summary['Swaps_Rank'] = summary['mean_Swaps'].rank()
        
        return summary.sort_values('Time_Rank')
    
    def best_algorithm_by_scenario(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Find the best algorithm for each scenario.
        
        Args:
            df: DataFrame with comparison results
        
        Returns:
            DataFrame with best algorithm per scenario
        """
        best_by_scenario = []
        
        for scenario in df['Scenario'].unique():
            scenario_data = df[df['Scenario'] == scenario]
            
            # Best by time
            best_time = scenario_data.loc[scenario_data['Time (s)'].idxmin()]
            
            # Best by comparisons
            best_comparisons = scenario_data.loc[scenario_data['Comparisons'].idxmin()]
            
            # Best by swaps
            best_swaps = scenario_data.loc[scenario_data['Swaps'].idxmin()]
            
            best_by_scenario.append({
                'Scenario': scenario,
                'Best_Time': best_time['Algorithm'],
                'Best_Time_Value': best_time['Time (s)'],
                'Best_Comparisons': best_comparisons['Algorithm'],
                'Best_Comparisons_Value': best_comparisons['Comparisons'],
                'Best_Swaps': best_swaps['Algorithm'],
                'Best_Swaps_Value': best_swaps['Swaps']
            })
        
        return pd.DataFrame(best_by_scenario)

def main():
    """Main function to run sorting algorithm comparison."""
    comparator = SortingComparator()
    
    # Run comprehensive comparison
    print("Running comprehensive comparison...")
    results_df = comparator.comprehensive_comparison(
        sizes=[100, 500, 1000, 2000],
        scenarios=['Random', 'Sorted', 'Reverse Sorted', 'Nearly Sorted']
    )
    
    # Generate summary
    print("\nGENERAL PERFORMANCE SUMMARY")
    print("=" * 70)
    summary = comparator.generate_summary_table(results_df)
    print(summary[['mean_Time (s)', 'mean_Comparisons', 'mean_Swaps', 'Time_Rank']].to_string())
    
    # Best algorithms by scenario
    print("\nBEST ALGORITHMS BY SCENARIO")
    print("=" * 70)
    best_by_scenario = comparator.best_algorithm_by_scenario(results_df)
    print(best_by_scenario[['Scenario', 'Best_Time', 'Best_Comparisons']].to_string(index=False))
    
    # Detailed comparison for a specific scenario
    print("\nDETAILED COMPARISON - Random Array (Size 1000)")
    print("=" * 70)
    detailed = comparator.compare_single_scenario('Random', 1000, verbose=True)
    
    # Plot comparisons
    print("\nGenerating comparison plots...")
    comparator.plot_comparison(results_df, 'Time (s)')
    comparator.plot_comparison(results_df, 'Comparisons')
    
    # Save results to CSV
    results_df.to_csv('sorting_comparison_results.csv', index=False)
    summary.to_csv('sorting_summary.csv')
    
    print("\nComparison complete! Results saved to CSV files.")
    print("Key Findings:")
    print("- Merge Sort: Consistent O(n log n) performance, good for large datasets")
    print("- Quick Sort: Fast average case, but can degrade to O(n²)")
    print("- Heap Sort: Guaranteed O(n log n), good worst-case performance")
    print("- Bubble Sort: Simple but inefficient, only for small datasets")

if __name__ == "__main__":
    main()
