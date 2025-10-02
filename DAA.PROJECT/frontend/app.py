"""
Flask Web Application for DAA Project
Beautiful frontend interface for algorithm visualization and interaction.
"""

from flask import Flask, render_template, jsonify, request
from flask_cors import CORS
import sys
import os
import json
import time
import random

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import our algorithms
from sorting.bubble_sort import bubble_sort
from sorting.merge_sort import merge_sort  
from sorting.quick_sort import quick_sort
from sorting.heap_sort import heap_sort

from searching.linear_search import linear_search
from searching.binary_search import binary_search
from searching.interpolation_search import interpolation_search

from data_structures.linked_list import SinglyLinkedList
from data_structures.stack import ArrayStack
from data_structures.queue import ArrayQueue
from data_structures.binary_tree import BinarySearchTree
from data_structures.heap import MinHeap, MaxHeap

from dynamic_programming.knapsack import KnapsackSolver
from dynamic_programming.longest_common_subsequence import LCSSolver

app = Flask(__name__)
CORS(app)

# Configure Flask
app.config['SECRET_KEY'] = 'daa-algorithms-visualization-2024'

@app.route('/')
def index():
    """Main dashboard page."""
    return render_template('index.html')

@app.route('/sorting')
def sorting_page():
    """Sorting algorithms visualization page."""
    return render_template('sorting.html')

@app.route('/searching')
def searching_page():
    """Searching algorithms visualization page."""
    return render_template('searching.html')

@app.route('/data-structures')
def data_structures_page():
    """Data structures visualization page."""
    return render_template('data_structures.html')

@app.route('/dynamic-programming')
def dynamic_programming_page():
    """Dynamic programming problems page."""
    return render_template('dynamic_programming.html')

@app.route('/performance')
def performance_page():
    """Performance comparison page."""
    return render_template('performance.html')

# API Endpoints

@app.route('/api/sort', methods=['POST'])
def sort_array():
    """API endpoint to sort an array using specified algorithm."""
    data = request.get_json()
    
    array = data.get('array', [])
    algorithm = data.get('algorithm', 'bubble')
    
    # Algorithm mapping
    algorithms = {
        'bubble': bubble_sort,
        'merge': merge_sort,
        'quick': quick_sort,
        'heap': heap_sort
    }
    
    if algorithm not in algorithms:
        return jsonify({'error': 'Invalid algorithm'}), 400
    
    try:
        sorted_array, stats = algorithms[algorithm](array.copy(), verbose=False)
        
        return jsonify({
            'original': array,
            'sorted': sorted_array,
            'stats': stats,
            'algorithm': algorithm.title() + ' Sort'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/search', methods=['POST'])
def search_array():
    """API endpoint to search in an array using specified algorithm."""
    data = request.get_json()
    
    array = data.get('array', [])
    target = data.get('target')
    algorithm = data.get('algorithm', 'linear')
    
    algorithms = {
        'linear': linear_search,
        'binary': binary_search,
        'interpolation': interpolation_search
    }
    
    if algorithm not in algorithms:
        return jsonify({'error': 'Invalid algorithm'}), 400
    
    try:
        # For binary and interpolation search, sort the array first
        if algorithm in ['binary', 'interpolation']:
            array = sorted(array)
        
        result, stats = algorithms[algorithm](array, target)
        
        return jsonify({
            'array': array,
            'target': target,
            'found': result is not None,
            'index': result,
            'stats': stats,
            'algorithm': algorithm.title() + ' Search'
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/data-structure/<structure>/<operation>', methods=['POST'])
def data_structure_operation(structure, operation):
    """API endpoint for data structure operations."""
    data = request.get_json()
    
    try:
        if structure == 'stack':
            stack = ArrayStack()
            
            # Perform operations based on request
            operations = data.get('operations', [])
            results = []
            
            for op in operations:
                if op['type'] == 'push':
                    success = stack.push(op['value'])
                    results.append({
                        'operation': f"push({op['value']})",
                        'success': success,
                        'stack_state': stack.to_list(),
                        'size': stack.size()
                    })
                elif op['type'] == 'pop':
                    value = stack.pop()
                    results.append({
                        'operation': 'pop()',
                        'value': value,
                        'stack_state': stack.to_list(),
                        'size': stack.size()
                    })
                elif op['type'] == 'peek':
                    value = stack.peek()
                    results.append({
                        'operation': 'peek()',
                        'value': value,
                        'stack_state': stack.to_list(),
                        'size': stack.size()
                    })
            
            return jsonify({
                'structure': 'Stack',
                'results': results,
                'final_state': stack.to_list()
            })
        
        elif structure == 'bst':
            bst = BinarySearchTree()
            
            operations = data.get('operations', [])
            results = []
            
            for op in operations:
                if op['type'] == 'insert':
                    bst.insert(op['value'])
                    results.append({
                        'operation': f"insert({op['value']})",
                        'inorder': bst.inorder_traversal(),
                        'size': len(bst)
                    })
                elif op['type'] == 'search':
                    found = bst.search(op['value'])
                    results.append({
                        'operation': f"search({op['value']})",
                        'found': found,
                        'inorder': bst.inorder_traversal()
                    })
                elif op['type'] == 'delete':
                    success = bst.delete(op['value'])
                    results.append({
                        'operation': f"delete({op['value']})",
                        'success': success,
                        'inorder': bst.inorder_traversal(),
                        'size': len(bst)
                    })
            
            return jsonify({
                'structure': 'Binary Search Tree',
                'results': results,
                'final_inorder': bst.inorder_traversal(),
                'final_preorder': bst.preorder_traversal(),
                'height': bst.height()
            })
        
        else:
            return jsonify({'error': 'Invalid data structure'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/knapsack', methods=['POST'])
def solve_knapsack():
    """API endpoint for knapsack problem."""
    data = request.get_json()
    
    weights = data.get('weights', [])
    values = data.get('values', [])
    capacity = data.get('capacity', 0)
    problem_type = data.get('type', '01')
    
    solver = KnapsackSolver()
    
    try:
        if problem_type == '01':
            max_value, selected_items = solver.knapsack_01_dp(weights, values, capacity)
            
            return jsonify({
                'problem_type': '0/1 Knapsack',
                'max_value': max_value,
                'selected_items': selected_items,
                'selected_weights': [weights[i] for i in selected_items],
                'selected_values': [values[i] for i in selected_items],
                'total_weight': sum(weights[i] for i in selected_items),
                'capacity': capacity
            })
        
        elif problem_type == 'unbounded':
            max_value, item_counts = solver.unbounded_knapsack(weights, values, capacity)
            
            return jsonify({
                'problem_type': 'Unbounded Knapsack',
                'max_value': max_value,
                'item_counts': item_counts,
                'total_weight': sum(weights[i] * item_counts[i] for i in range(len(weights))),
                'capacity': capacity
            })
        
        elif problem_type == 'fractional':
            max_value, fractions = solver.fractional_knapsack(weights, values, capacity)
            
            return jsonify({
                'problem_type': 'Fractional Knapsack',
                'max_value': max_value,
                'fractions': fractions,
                'total_weight': sum(weights[i] * fractions[i] for i in range(len(weights))),
                'capacity': capacity
            })
        
        else:
            return jsonify({'error': 'Invalid knapsack type'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/lcs', methods=['POST'])
def solve_lcs():
    """API endpoint for Longest Common Subsequence."""
    data = request.get_json()
    
    text1 = data.get('text1', '')
    text2 = data.get('text2', '')
    
    solver = LCSSolver()
    
    try:
        lcs_length, lcs_string = solver.lcs_dp(text1, text2)
        edit_distance = solver.edit_distance(text1, text2)
        
        return jsonify({
            'text1': text1,
            'text2': text2,
            'lcs_length': lcs_length,
            'lcs_string': lcs_string,
            'edit_distance': edit_distance,
            'similarity': (2 * lcs_length) / (len(text1) + len(text2)) * 100 if (len(text1) + len(text2)) > 0 else 0
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/performance-comparison', methods=['POST'])
def performance_comparison():
    """API endpoint for algorithm performance comparison."""
    data = request.get_json()
    
    algorithm_type = data.get('type', 'sorting')
    sizes = data.get('sizes', [100, 500, 1000])
    
    try:
        if algorithm_type == 'sorting':
            algorithms = {
                'Bubble Sort': bubble_sort,
                'Merge Sort': merge_sort,
                'Quick Sort': quick_sort,
                'Heap Sort': heap_sort
            }
            
            results = {}
            
            for size in sizes:
                # Generate random array
                test_array = [random.randint(1, 1000) for _ in range(size)]
                size_results = {}
                
                for alg_name, alg_func in algorithms.items():
                    start_time = time.time()
                    _, stats = alg_func(test_array.copy())
                    end_time = time.time()
                    
                    size_results[alg_name] = {
                        'time': end_time - start_time,
                        'comparisons': stats.get('comparisons', 0),
                        'swaps': stats.get('swaps', 0)
                    }
                
                results[size] = size_results
            
            return jsonify({
                'type': 'Sorting Algorithms',
                'results': results,
                'sizes': sizes
            })
        
        elif algorithm_type == 'searching':
            algorithms = {
                'Linear Search': linear_search,
                'Binary Search': binary_search
            }
            
            results = {}
            
            for size in sizes:
                # Generate sorted array for fair comparison
                test_array = sorted([random.randint(1, 1000) for _ in range(size)])
                target = random.choice(test_array)
                size_results = {}
                
                for alg_name, alg_func in algorithms.items():
                    start_time = time.time()
                    _, stats = alg_func(test_array, target)
                    end_time = time.time()
                    
                    size_results[alg_name] = {
                        'time': end_time - start_time,
                        'comparisons': stats.get('comparisons', 0)
                    }
                
                results[size] = size_results
            
            return jsonify({
                'type': 'Searching Algorithms',
                'results': results,
                'sizes': sizes
            })
        
        else:
            return jsonify({'error': 'Invalid algorithm type'}), 400
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-data', methods=['POST'])
def generate_data():
    """Generate test data for algorithms."""
    data = request.get_json()
    
    data_type = data.get('type', 'random')
    size = data.get('size', 10)
    
    try:
        if data_type == 'random':
            array = [random.randint(1, 100) for _ in range(size)]
        elif data_type == 'sorted':
            array = list(range(1, size + 1))
        elif data_type == 'reverse':
            array = list(range(size, 0, -1))
        elif data_type == 'nearly_sorted':
            array = list(range(1, size + 1))
            # Swap a few elements
            for _ in range(size // 10):
                i, j = random.randint(0, size-1), random.randint(0, size-1)
                array[i], array[j] = array[j], array[i]
        else:
            return jsonify({'error': 'Invalid data type'}), 400
        
        return jsonify({
            'array': array,
            'type': data_type,
            'size': size
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("🚀 Starting DAA Algorithms Visualization Server")
    print("📊 Access the dashboard at: http://localhost:5000")
    print("🔧 Debug mode: ON")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
