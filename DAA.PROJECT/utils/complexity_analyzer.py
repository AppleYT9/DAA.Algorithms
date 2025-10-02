"""
Algorithm Complexity Analyzer
Tools for analyzing and visualizing algorithm performance and complexity.
"""

import time
import random
import matplotlib.pyplot as plt
import numpy as np
from typing import List, Callable, Dict, Tuple, Any
import math

class ComplexityAnalyzer:
    """Analyze and visualize algorithm complexity."""
    
    def __init__(self):
        self.results = {}
    
    def time_algorithm(self, algorithm: Callable, data_generator: Callable, 
                      sizes: List[int], iterations: int = 3) -> Dict[int, float]:
        """
        Time an algorithm with different input sizes.
        
        Args:
            algorithm: Algorithm function to test
            data_generator: Function that generates test data given size
            sizes: List of input sizes to test
            iterations: Number of iterations to average
        
        Returns:
            Dictionary mapping size to average execution time
        """
        results = {}
        
        for size in sizes:
            times = []
            
            for _ in range(iterations):
                # Generate test data
                data = data_generator(size)
                
                # Time the algorithm
                start_time = time.time()
                algorithm(data)
                end_time = time.time()
                
                times.append(end_time - start_time)
            
            # Average the times
            results[size] = sum(times) / len(times)
        
        return results
    
    def compare_algorithms(self, algorithms: Dict[str, Callable], 
                          data_generator: Callable, sizes: List[int]) -> Dict[str, Dict[int, float]]:
        """
        Compare multiple algorithms.
        
        Args:
            algorithms: Dictionary of algorithm name -> function
            data_generator: Function to generate test data
            sizes: List of input sizes to test
        
        Returns:
            Dictionary of algorithm results
        """
        results = {}
        
        for name, algorithm in algorithms.items():
            print(f"Testing {name}...")
            results[name] = self.time_algorithm(algorithm, data_generator, sizes)
        
        return results
    
    def plot_complexity(self, results: Dict[str, Dict[int, float]], 
                       title: str = "Algorithm Complexity Comparison",
                       theoretical_curves: Dict[str, Callable] = None):
        """
        Plot complexity comparison.
        
        Args:
            results: Results from compare_algorithms
            title: Plot title
            theoretical_curves: Dictionary of curve name -> function(n)
        """
        plt.figure(figsize=(12, 8))
        
        # Plot actual results
        for algorithm_name, size_times in results.items():
            sizes = list(size_times.keys())
            times = list(size_times.values())
            plt.plot(sizes, times, 'o-', label=f"{algorithm_name} (actual)", linewidth=2)
        
        # Plot theoretical curves if provided
        if theoretical_curves:
            sizes = list(next(iter(results.values())).keys())
            max_size = max(sizes)
            x_theoretical = np.linspace(min(sizes), max_size, 100)
            
            for curve_name, curve_func in theoretical_curves.items():
                y_theoretical = [curve_func(x) for x in x_theoretical]
                # Normalize to match scale of actual results
                if y_theoretical and max(y_theoretical) > 0:
                    scale_factor = max(max(times.values()) for times in results.values()) / max(y_theoretical)
                    y_theoretical = [y * scale_factor for y in y_theoretical]
                
                plt.plot(x_theoretical, y_theoretical, '--', label=f"{curve_name} (theoretical)", alpha=0.7)
        
        plt.xlabel('Input Size (n)')
        plt.ylabel('Time (seconds)')
        plt.title(title)
        plt.legend()
        plt.grid(True, alpha=0.3)
        plt.yscale('log')
        plt.xscale('log')
        
        plt.tight_layout()
        plt.show()
    
    def analyze_growth_rate(self, results: Dict[int, float]) -> str:
        """
        Analyze the growth rate of an algorithm.
        
        Args:
            results: Dictionary of size -> time
        
        Returns:
            Estimated complexity class
        """
        sizes = sorted(results.keys())
        times = [results[size] for size in sizes]
        
        if len(sizes) < 3:
            return "Insufficient data for analysis"
        
        # Calculate ratios for consecutive measurements
        ratios = []
        size_ratios = []
        
        for i in range(1, len(sizes)):
            if times[i-1] > 0:
                time_ratio = times[i] / times[i-1]
                size_ratio = sizes[i] / sizes[i-1]
                ratios.append(time_ratio)
                size_ratios.append(size_ratio)
        
        if not ratios:
            return "Unable to analyze (zero times)"
        
        avg_ratio = sum(ratios) / len(ratios)
        avg_size_ratio = sum(size_ratios) / len(size_ratios)
        
        # Estimate complexity based on ratios
        if avg_ratio < 1.2:
            return "O(1) - Constant"
        elif avg_ratio < avg_size_ratio * 1.2:
            return "O(n) - Linear"
        elif avg_ratio < (avg_size_ratio ** 1.5) * 1.2:
            return "O(n log n) - Linearithmic"
        elif avg_ratio < (avg_size_ratio ** 2) * 1.2:
            return "O(n²) - Quadratic"
        elif avg_ratio < (avg_size_ratio ** 3) * 1.2:
            return "O(n³) - Cubic"
        else:
            return "O(2^n) or worse - Exponential/Factorial"
    
    def memory_analysis(self, algorithm: Callable, data_generator: Callable, 
                       sizes: List[int]) -> Dict[int, int]:
        """
        Analyze memory usage (simplified - counts recursive calls).
        
        Args:
            algorithm: Algorithm to analyze
            data_generator: Data generator function
            sizes: Input sizes to test
        
        Returns:
            Dictionary of size -> estimated memory usage
        """
        results = {}
        
        for size in sizes:
            data = data_generator(size)
            
            # This is a simplified approach - in practice, you'd use memory profiling tools
            # For now, we'll estimate based on input size and algorithm type
            if hasattr(algorithm, '__name__'):
                if 'recursive' in algorithm.__name__.lower():
                    # Estimate recursive stack depth
                    results[size] = int(math.log2(size)) if size > 0 else 0
                else:
                    # Estimate iterative memory usage
                    results[size] = size
            else:
                results[size] = size
        
        return results
    
    def generate_complexity_report(self, algorithms: Dict[str, Callable],
                                 data_generator: Callable, sizes: List[int]) -> str:
        """
        Generate a comprehensive complexity report.
        
        Args:
            algorithms: Dictionary of algorithms to analyze
            data_generator: Data generator function
            sizes: Input sizes to test
        
        Returns:
            Formatted complexity report
        """
        results = self.compare_algorithms(algorithms, data_generator, sizes)
        
        report = "ALGORITHM COMPLEXITY ANALYSIS REPORT\n"
        report += "=" * 50 + "\n\n"
        
        for algorithm_name, size_times in results.items():
            report += f"Algorithm: {algorithm_name}\n"
            report += "-" * 30 + "\n"
            
            # Time complexity analysis
            complexity_estimate = self.analyze_growth_rate(size_times)
            report += f"Estimated Time Complexity: {complexity_estimate}\n"
            
            # Performance data
            report += "Performance Data:\n"
            for size, time_taken in sorted(size_times.items()):
                report += f"  Size {size:6d}: {time_taken:.6f} seconds\n"
            
            # Memory analysis
            memory_usage = self.memory_analysis(algorithms[algorithm_name], data_generator, sizes)
            report += "Estimated Memory Usage:\n"
            for size, memory in sorted(memory_usage.items()):
                report += f"  Size {size:6d}: {memory:6d} units\n"
            
            report += "\n"
        
        return report

# Predefined complexity functions for theoretical comparison
class ComplexityFunctions:
    """Standard complexity functions for comparison."""
    
    @staticmethod
    def constant(n):
        return 1
    
    @staticmethod
    def logarithmic(n):
        return math.log2(n) if n > 0 else 0
    
    @staticmethod
    def linear(n):
        return n
    
    @staticmethod
    def linearithmic(n):
        return n * math.log2(n) if n > 0 else 0
    
    @staticmethod
    def quadratic(n):
        return n * n
    
    @staticmethod
    def cubic(n):
        return n * n * n
    
    @staticmethod
    def exponential(n):
        return 2 ** min(n, 20)  # Cap to prevent overflow

# Data generators for testing
class DataGenerators:
    """Common data generators for algorithm testing."""
    
    @staticmethod
    def random_array(size: int) -> List[int]:
        """Generate random array of integers."""
        return [random.randint(1, 1000) for _ in range(size)]
    
    @staticmethod
    def sorted_array(size: int) -> List[int]:
        """Generate sorted array."""
        return list(range(1, size + 1))
    
    @staticmethod
    def reverse_sorted_array(size: int) -> List[int]:
        """Generate reverse sorted array."""
        return list(range(size, 0, -1))
    
    @staticmethod
    def random_string(size: int) -> str:
        """Generate random string."""
        import string
        return ''.join(random.choices(string.ascii_lowercase, k=size))
    
    @staticmethod
    def binary_string(size: int) -> str:
        """Generate binary string."""
        return ''.join(random.choices('01', k=size))

def demo_complexity_analysis():
    """Demonstrate complexity analysis tools."""
    print("COMPLEXITY ANALYSIS DEMONSTRATION")
    print("=" * 50)
    
    analyzer = ComplexityAnalyzer()
    
    # Example: Analyze different sorting algorithms
    def bubble_sort_simple(arr):
        """Simple bubble sort for testing."""
        arr = arr.copy()
        n = len(arr)
        for i in range(n):
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
        return arr
    
    def merge_sort_simple(arr):
        """Simple merge sort for testing."""
        if len(arr) <= 1:
            return arr
        
        mid = len(arr) // 2
        left = merge_sort_simple(arr[:mid])
        right = merge_sort_simple(arr[mid:])
        
        return merge(left, right)
    
    def merge(left, right):
        """Helper function for merge sort."""
        result = []
        i = j = 0
        
        while i < len(left) and j < len(right):
            if left[i] <= right[j]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1
        
        result.extend(left[i:])
        result.extend(right[j:])
        return result
    
    # Define algorithms to compare
    algorithms = {
        'Bubble Sort': bubble_sort_simple,
        'Merge Sort': merge_sort_simple,
    }
    
    # Test with different sizes
    sizes = [10, 50, 100, 200, 500]
    
    print("Analyzing sorting algorithms...")
    results = analyzer.compare_algorithms(algorithms, DataGenerators.random_array, sizes)
    
    # Generate report
    report = analyzer.generate_complexity_report(algorithms, DataGenerators.random_array, sizes)
    print(report)
    
    # Plot comparison with theoretical curves
    theoretical_curves = {
        'O(n²)': ComplexityFunctions.quadratic,
        'O(n log n)': ComplexityFunctions.linearithmic,
    }
    
    print("Generating complexity plot...")
    analyzer.plot_complexity(results, "Sorting Algorithm Complexity", theoretical_curves)
    
    # Analyze individual algorithm growth rates
    print("Individual Growth Rate Analysis:")
    print("-" * 40)
    
    for algorithm_name, size_times in results.items():
        complexity = analyzer.analyze_growth_rate(size_times)
        print(f"{algorithm_name:15}: {complexity}")

if __name__ == "__main__":
    demo_complexity_analysis()
