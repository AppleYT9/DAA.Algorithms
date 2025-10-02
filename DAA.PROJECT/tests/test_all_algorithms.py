"""
Comprehensive test suite for all algorithms and data structures.
"""

import sys
import os
import unittest
from typing import List

# Add parent directories to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import modules
from sorting.bubble_sort import bubble_sort
from sorting.merge_sort import merge_sort
from sorting.quick_sort import quick_sort
from sorting.heap_sort import heap_sort

from searching.linear_search import linear_search
from searching.binary_search import binary_search
from searching.interpolation_search import interpolation_search

from data_structures.linked_list import SinglyLinkedList, DoublyLinkedList
from data_structures.stack import ArrayStack, LinkedStack
from data_structures.queue import ArrayQueue, LinkedQueue
from data_structures.binary_tree import BinaryTree, BinarySearchTree
from data_structures.heap import MinHeap, MaxHeap

from graphs.graph_representation import AdjacencyListGraph
from graphs.dfs_bfs import GraphTraversal

from dynamic_programming.knapsack import KnapsackSolver
from dynamic_programming.longest_common_subsequence import LCSSolver

class TestSortingAlgorithms(unittest.TestCase):
    """Test cases for sorting algorithms."""
    
    def setUp(self):
        self.test_arrays = [
            [],
            [1],
            [3, 1, 4, 1, 5, 9, 2, 6, 5],
            [5, 4, 3, 2, 1],  # Reverse sorted
            [1, 2, 3, 4, 5],  # Already sorted
            [3, 3, 3, 3, 3],  # All equal
        ]
        
        self.expected_results = [
            [],
            [1],
            [1, 1, 2, 3, 4, 5, 5, 6, 9],
            [1, 2, 3, 4, 5],
            [1, 2, 3, 4, 5],
            [3, 3, 3, 3, 3],
        ]
    
    def test_bubble_sort(self):
        """Test bubble sort algorithm."""
        for i, arr in enumerate(self.test_arrays):
            with self.subTest(i=i):
                result, _ = bubble_sort(arr.copy())
                self.assertEqual(result, self.expected_results[i])
    
    def test_merge_sort(self):
        """Test merge sort algorithm."""
        for i, arr in enumerate(self.test_arrays):
            with self.subTest(i=i):
                result, _ = merge_sort(arr.copy())
                self.assertEqual(result, self.expected_results[i])
    
    def test_quick_sort(self):
        """Test quick sort algorithm."""
        for i, arr in enumerate(self.test_arrays):
            with self.subTest(i=i):
                result, _ = quick_sort(arr.copy())
                self.assertEqual(result, self.expected_results[i])
    
    def test_heap_sort(self):
        """Test heap sort algorithm."""
        for i, arr in enumerate(self.test_arrays):
            with self.subTest(i=i):
                result, _ = heap_sort(arr.copy())
                self.assertEqual(result, self.expected_results[i])

class TestSearchingAlgorithms(unittest.TestCase):
    """Test cases for searching algorithms."""
    
    def setUp(self):
        self.sorted_array = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19]
        self.unsorted_array = [3, 1, 4, 1, 5, 9, 2, 6, 5]
    
    def test_linear_search(self):
        """Test linear search algorithm."""
        # Test found cases
        result, _ = linear_search(self.unsorted_array, 5)
        self.assertEqual(result, 4)  # First occurrence
        
        # Test not found case
        result, _ = linear_search(self.unsorted_array, 10)
        self.assertIsNone(result)
        
        # Test empty array
        result, _ = linear_search([], 5)
        self.assertIsNone(result)
    
    def test_binary_search(self):
        """Test binary search algorithm."""
        # Test found cases
        result, _ = binary_search(self.sorted_array, 7)
        self.assertEqual(result, 3)
        
        # Test not found case
        result, _ = binary_search(self.sorted_array, 8)
        self.assertIsNone(result)
        
        # Test empty array
        result, _ = binary_search([], 5)
        self.assertIsNone(result)
    
    def test_interpolation_search(self):
        """Test interpolation search algorithm."""
        uniform_array = list(range(1, 21))  # [1, 2, 3, ..., 20]
        
        # Test found case
        result, _ = interpolation_search(uniform_array, 10)
        self.assertEqual(result, 9)  # 0-indexed
        
        # Test not found case
        result, _ = interpolation_search(uniform_array, 25)
        self.assertIsNone(result)

class TestDataStructures(unittest.TestCase):
    """Test cases for data structures."""
    
    def test_singly_linked_list(self):
        """Test singly linked list operations."""
        ll = SinglyLinkedList()
        
        # Test empty list
        self.assertTrue(ll.is_empty())
        self.assertEqual(ll.get_size(), 0)
        
        # Test insertions
        ll.insert_at_head(1)
        ll.insert_at_tail(2)
        ll.insert_at_position(3, 1)
        
        self.assertEqual(ll.to_list(), [1, 3, 2])
        self.assertEqual(ll.get_size(), 3)
        
        # Test search
        self.assertEqual(ll.search(3), 1)
        self.assertEqual(ll.search(5), -1)
        
        # Test deletions
        self.assertEqual(ll.delete_at_head(), 1)
        self.assertTrue(ll.delete_by_value(3))
        self.assertEqual(ll.to_list(), [2])
    
    def test_doubly_linked_list(self):
        """Test doubly linked list operations."""
        dll = DoublyLinkedList()
        
        # Test insertions
        dll.insert_at_head(1)
        dll.insert_at_tail(2)
        dll.insert_at_head(0)
        
        self.assertEqual(dll.to_list(), [0, 1, 2])
        self.assertEqual(dll.to_list_reverse(), [2, 1, 0])
        
        # Test deletions
        self.assertEqual(dll.delete_at_head(), 0)
        self.assertEqual(dll.delete_at_tail(), 2)
        self.assertEqual(dll.to_list(), [1])
    
    def test_array_stack(self):
        """Test array-based stack operations."""
        stack = ArrayStack()
        
        # Test empty stack
        self.assertTrue(stack.is_empty())
        self.assertIsNone(stack.pop())
        self.assertIsNone(stack.peek())
        
        # Test push operations
        self.assertTrue(stack.push(1))
        self.assertTrue(stack.push(2))
        self.assertTrue(stack.push(3))
        
        self.assertEqual(stack.size(), 3)
        self.assertEqual(stack.peek(), 3)
        
        # Test pop operations
        self.assertEqual(stack.pop(), 3)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.size(), 1)
    
    def test_linked_stack(self):
        """Test linked list-based stack operations."""
        stack = LinkedStack()
        
        # Test operations similar to array stack
        stack.push(1)
        stack.push(2)
        
        self.assertEqual(stack.peek(), 2)
        self.assertEqual(stack.pop(), 2)
        self.assertEqual(stack.size(), 1)
    
    def test_array_queue(self):
        """Test array-based queue operations."""
        queue = ArrayQueue()
        
        # Test empty queue
        self.assertTrue(queue.is_empty())
        self.assertIsNone(queue.dequeue())
        self.assertIsNone(queue.front())
        
        # Test enqueue operations
        self.assertTrue(queue.enqueue(1))
        self.assertTrue(queue.enqueue(2))
        self.assertTrue(queue.enqueue(3))
        
        self.assertEqual(queue.size(), 3)
        self.assertEqual(queue.front(), 1)
        self.assertEqual(queue.rear(), 3)
        
        # Test dequeue operations
        self.assertEqual(queue.dequeue(), 1)
        self.assertEqual(queue.dequeue(), 2)
        self.assertEqual(queue.size(), 1)
    
    def test_linked_queue(self):
        """Test linked list-based queue operations."""
        queue = LinkedQueue()
        
        # Test operations similar to array queue
        queue.enqueue(1)
        queue.enqueue(2)
        
        self.assertEqual(queue.front(), 1)
        self.assertEqual(queue.dequeue(), 1)
        self.assertEqual(queue.size(), 1)
    
    def test_binary_tree(self):
        """Test binary tree operations."""
        bt = BinaryTree()
        
        # Test empty tree
        self.assertTrue(bt.is_empty())
        self.assertEqual(bt.height(), -1)
        
        # Test insertions
        elements = [1, 2, 3, 4, 5]
        for elem in elements:
            bt.insert(elem)
        
        self.assertEqual(bt.count_nodes(), 5)
        self.assertTrue(bt.search(3))
        self.assertFalse(bt.search(10))
        
        # Test traversals
        inorder = bt.inorder_traversal()
        self.assertEqual(len(inorder), 5)
        self.assertIn(1, inorder)
    
    def test_binary_search_tree(self):
        """Test binary search tree operations."""
        bst = BinarySearchTree()
        
        # Test insertions
        elements = [50, 30, 70, 20, 40, 60, 80]
        for elem in elements:
            bst.insert(elem)
        
        # Test BST property (inorder traversal should be sorted)
        inorder = bst.inorder_traversal()
        self.assertEqual(inorder, sorted(elements))
        
        # Test search
        self.assertTrue(bst.search(40))
        self.assertFalse(bst.search(90))
        
        # Test min/max
        self.assertEqual(bst.find_min(), 20)
        self.assertEqual(bst.find_max(), 80)
        
        # Test deletion
        self.assertTrue(bst.delete(20))
        self.assertFalse(bst.search(20))
    
    def test_min_heap(self):
        """Test min heap operations."""
        heap = MinHeap()
        
        # Test empty heap
        self.assertTrue(heap.is_empty())
        self.assertIsNone(heap.extract_min())
        
        # Test insertions
        elements = [20, 15, 30, 10, 5, 25, 40]
        for elem in elements:
            heap.insert(elem)
        
        self.assertEqual(heap.get_size(), 7)
        self.assertEqual(heap.peek_min(), 5)
        
        # Test extraction (should come out in sorted order)
        extracted = []
        while not heap.is_empty():
            extracted.append(heap.extract_min())
        
        self.assertEqual(extracted, sorted(elements))
    
    def test_max_heap(self):
        """Test max heap operations."""
        heap = MaxHeap([3, 9, 2, 1, 4, 5])
        
        self.assertEqual(heap.peek_max(), 9)
        
        # Test extraction
        self.assertEqual(heap.extract_max(), 9)
        self.assertEqual(heap.extract_max(), 5)
        self.assertEqual(heap.get_size(), 4)

class TestGraphAlgorithms(unittest.TestCase):
    """Test cases for graph algorithms."""
    
    def setUp(self):
        # Create a sample graph
        self.graph = AdjacencyListGraph(directed=False)
        edges = [
            ('A', 'B'), ('A', 'C'), ('B', 'D'), ('B', 'E'),
            ('C', 'F'), ('E', 'F'), ('D', 'G'), ('F', 'G')
        ]
        
        for source, dest in edges:
            self.graph.add_edge(source, dest)
        
        self.traversal = GraphTraversal(self.graph)
    
    def test_graph_representation(self):
        """Test graph representation."""
        self.assertEqual(self.graph.get_vertex_count(), 7)
        self.assertEqual(self.graph.get_edge_count(), 8)
        
        self.assertTrue(self.graph.has_edge('A', 'B'))
        self.assertFalse(self.graph.has_edge('A', 'G'))
        
        neighbors = self.graph.get_neighbors('A')
        neighbor_vertices = [neighbor for neighbor, _ in neighbors]
        self.assertIn('B', neighbor_vertices)
        self.assertIn('C', neighbor_vertices)
    
    def test_dfs_traversal(self):
        """Test depth-first search traversal."""
        dfs_result = self.traversal.dfs_recursive('A')
        
        # Check that all vertices are visited
        self.assertEqual(len(dfs_result), 7)
        self.assertIn('A', dfs_result)
        self.assertIn('G', dfs_result)
        
        # Check that A is the first vertex (starting point)
        self.assertEqual(dfs_result[0], 'A')
    
    def test_bfs_traversal(self):
        """Test breadth-first search traversal."""
        bfs_result = self.traversal.bfs('A')
        
        # Check that all vertices are visited
        self.assertEqual(len(bfs_result), 7)
        self.assertIn('A', bfs_result)
        self.assertIn('G', bfs_result)
        
        # Check that A is the first vertex (starting point)
        self.assertEqual(bfs_result[0], 'A')
    
    def test_shortest_path(self):
        """Test shortest path finding."""
        shortest_path = self.traversal.bfs_shortest_path('A', 'G')
        
        self.assertIsNotNone(shortest_path)
        self.assertEqual(shortest_path[0], 'A')
        self.assertEqual(shortest_path[-1], 'G')
        
        # Test non-existent path
        isolated_graph = AdjacencyListGraph(directed=False)
        isolated_graph.add_vertex('X')
        isolated_graph.add_vertex('Y')
        isolated_traversal = GraphTraversal(isolated_graph)
        
        no_path = isolated_traversal.bfs_shortest_path('X', 'Y')
        self.assertIsNone(no_path)
    
    def test_connected_components(self):
        """Test connected components finding."""
        components = self.traversal.find_connected_components()
        
        # Our test graph should have one connected component
        self.assertEqual(len(components), 1)
        self.assertEqual(len(components[0]), 7)
        
        self.assertTrue(self.traversal.is_connected())
    
    def test_cycle_detection(self):
        """Test cycle detection."""
        # Our test graph has cycles
        self.assertTrue(self.traversal.has_cycle_undirected())

class TestDynamicProgramming(unittest.TestCase):
    """Test cases for dynamic programming algorithms."""
    
    def test_knapsack_01(self):
        """Test 0/1 knapsack problem."""
        solver = KnapsackSolver()
        
        weights = [10, 20, 30]
        values = [60, 100, 120]
        capacity = 50
        
        # Test different approaches
        max_value_recursive = solver.knapsack_01_recursive(weights, values, capacity)
        max_value_memo = solver.knapsack_01_memoized(weights, values, capacity)
        max_value_dp, selected_items = solver.knapsack_01_dp(weights, values, capacity)
        max_value_opt = solver.knapsack_01_optimized(weights, values, capacity)
        
        # All approaches should give same result
        expected_value = 220  # Items 1 and 2 (weights 20+30=50, values 100+120=220)
        
        self.assertEqual(max_value_recursive, expected_value)
        self.assertEqual(max_value_memo, expected_value)
        self.assertEqual(max_value_dp, expected_value)
        self.assertEqual(max_value_opt, expected_value)
        
        # Check selected items
        selected_weights = [weights[i] for i in selected_items]
        selected_values = [values[i] for i in selected_items]
        
        self.assertLessEqual(sum(selected_weights), capacity)
        self.assertEqual(sum(selected_values), expected_value)
    
    def test_unbounded_knapsack(self):
        """Test unbounded knapsack problem."""
        solver = KnapsackSolver()
        
        weights = [1, 3, 4, 5]
        values = [1, 4, 5, 7]
        capacity = 7
        
        max_value, item_counts = solver.unbounded_knapsack(weights, values, capacity)
        
        # Verify that total weight doesn't exceed capacity
        total_weight = sum(weights[i] * item_counts[i] for i in range(len(weights)))
        self.assertLessEqual(total_weight, capacity)
        
        # Verify that total value matches
        total_value = sum(values[i] * item_counts[i] for i in range(len(values)))
        self.assertEqual(total_value, max_value)
    
    def test_lcs_algorithms(self):
        """Test longest common subsequence algorithms."""
        solver = LCSSolver()
        
        text1 = "ABCDGH"
        text2 = "AEDFHR"
        
        # Test different approaches
        lcs_length_recursive = solver.lcs_recursive(text1, text2)
        lcs_length_memo = solver.lcs_memoized(text1, text2)
        lcs_length_dp, lcs_string = solver.lcs_dp(text1, text2)
        lcs_length_opt = solver.lcs_optimized(text1, text2)
        
        expected_length = 3  # "ADH"
        
        # All approaches should give same result
        self.assertEqual(lcs_length_recursive, expected_length)
        self.assertEqual(lcs_length_memo, expected_length)
        self.assertEqual(lcs_length_dp, expected_length)
        self.assertEqual(lcs_length_opt, expected_length)
        
        # Check that LCS string has correct length
        self.assertEqual(len(lcs_string), expected_length)
        
        # Verify that LCS string is subsequence of both strings
        def is_subsequence(s: str, t: str) -> bool:
            i = 0
            for char in t:
                if i < len(s) and s[i] == char:
                    i += 1
            return i == len(s)
        
        self.assertTrue(is_subsequence(lcs_string, text1))
        self.assertTrue(is_subsequence(lcs_string, text2))
    
    def test_edit_distance(self):
        """Test edit distance calculation."""
        solver = LCSSolver()
        
        # Test cases
        test_cases = [
            ("kitten", "sitting", 3),
            ("saturday", "sunday", 3),
            ("", "abc", 3),
            ("abc", "", 3),
            ("same", "same", 0),
        ]
        
        for text1, text2, expected_distance in test_cases:
            with self.subTest(text1=text1, text2=text2):
                distance = solver.edit_distance(text1, text2)
                self.assertEqual(distance, expected_distance)

class TestPerformance(unittest.TestCase):
    """Performance tests for algorithms."""
    
    def test_sorting_performance(self):
        """Test that sorting algorithms actually sort correctly."""
        import random
        
        # Generate larger test array
        test_array = [random.randint(1, 1000) for _ in range(100)]
        expected_result = sorted(test_array)
        
        # Test all sorting algorithms
        sorting_algorithms = [
            ("Bubble Sort", bubble_sort),
            ("Merge Sort", merge_sort),
            ("Quick Sort", quick_sort),
            ("Heap Sort", heap_sort),
        ]
        
        for name, sort_func in sorting_algorithms:
            with self.subTest(algorithm=name):
                result, _ = sort_func(test_array.copy())
                self.assertEqual(result, expected_result)
    
    def test_search_performance(self):
        """Test that search algorithms find correct elements."""
        import random
        
        # Generate test data
        sorted_array = sorted([random.randint(1, 1000) for _ in range(100)])
        target = random.choice(sorted_array)
        
        # Test search algorithms
        linear_result, _ = linear_search(sorted_array, target)
        binary_result, _ = binary_search(sorted_array, target)
        
        # Both should find the element
        self.assertIsNotNone(linear_result)
        self.assertIsNotNone(binary_result)
        
        # Both should find same element value
        self.assertEqual(sorted_array[linear_result], target)
        self.assertEqual(sorted_array[binary_result], target)

def run_all_tests():
    """Run all test suites."""
    print("RUNNING COMPREHENSIVE TEST SUITE")
    print("=" * 50)
    
    # Create test suite
    test_suite = unittest.TestSuite()
    
    # Add test cases
    test_classes = [
        TestSortingAlgorithms,
        TestSearchingAlgorithms,
        TestDataStructures,
        TestGraphAlgorithms,
        TestDynamicProgramming,
        TestPerformance,
    ]
    
    for test_class in test_classes:
        tests = unittest.TestLoader().loadTestsFromTestCase(test_class)
        test_suite.addTests(tests)
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(test_suite)
    
    # Print summary
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    
    if result.failures:
        print("\nFAILURES:")
        for test, traceback in result.failures:
            print(f"- {test}: {traceback}")
    
    if result.errors:
        print("\nERRORS:")
        for test, traceback in result.errors:
            print(f"- {test}: {traceback}")
    
    success_rate = ((result.testsRun - len(result.failures) - len(result.errors)) / result.testsRun) * 100
    print(f"\nSuccess Rate: {success_rate:.1f}%")
    
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
