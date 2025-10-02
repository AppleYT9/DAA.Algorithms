"""
Depth-First Search (DFS) and Breadth-First Search (BFS) Implementations
Graph traversal algorithms with various applications.
"""

from typing import Any, List, Set, Dict, Optional, Callable
from collections import deque, defaultdict
import time
from .graph_representation import AdjacencyListGraph

class GraphTraversal:
    """Graph traversal algorithms implementation."""
    
    def __init__(self, graph: AdjacencyListGraph):
        self.graph = graph
    
    # Depth-First Search Implementations
    
    def dfs_recursive(self, start: Any, visited: Optional[Set[Any]] = None, 
                     visit_callback: Optional[Callable] = None) -> List[Any]:
        """
        Recursive Depth-First Search.
        
        Time Complexity: O(V + E)
        Space Complexity: O(V) - for recursion stack
        
        Args:
            start: Starting vertex
            visited: Set of visited vertices (for internal use)
            visit_callback: Optional callback function called for each vertex
        
        Returns:
            List of vertices in DFS order
        """
        if visited is None:
            visited = set()
        
        result = []
        
        def dfs_helper(vertex: Any):
            visited.add(vertex)
            result.append(vertex)
            
            if visit_callback:
                visit_callback(vertex)
            
            # Visit all unvisited neighbors
            for neighbor, _ in self.graph.get_neighbors(vertex):
                if neighbor not in visited:
                    dfs_helper(neighbor)
        
        if start in self.graph.get_vertices():
            dfs_helper(start)
        
        return result
    
    def dfs_iterative(self, start: Any, visit_callback: Optional[Callable] = None) -> List[Any]:
        """
        Iterative Depth-First Search using stack.
        
        Time Complexity: O(V + E)
        Space Complexity: O(V) - for stack and visited set
        
        Args:
            start: Starting vertex
            visit_callback: Optional callback function called for each vertex
        
        Returns:
            List of vertices in DFS order
        """
        if start not in self.graph.get_vertices():
            return []
        
        visited = set()
        stack = [start]
        result = []
        
        while stack:
            vertex = stack.pop()
            
            if vertex not in visited:
                visited.add(vertex)
                result.append(vertex)
                
                if visit_callback:
                    visit_callback(vertex)
                
                # Add neighbors to stack (in reverse order to maintain left-to-right traversal)
                neighbors = self.graph.get_neighbors(vertex)
                for neighbor, _ in reversed(neighbors):
                    if neighbor not in visited:
                        stack.append(neighbor)
        
        return result
    
    def dfs_all_paths(self, start: Any, end: Any, max_length: Optional[int] = None) -> List[List[Any]]:
        """
        Find all paths between start and end vertices using DFS.
        
        Args:
            start: Starting vertex
            end: Target vertex
            max_length: Maximum path length (to prevent infinite loops)
        
        Returns:
            List of all paths from start to end
        """
        if start not in self.graph.get_vertices() or end not in self.graph.get_vertices():
            return []
        
        all_paths = []
        
        def dfs_paths(current: Any, target: Any, path: List[Any], visited: Set[Any]):
            if max_length and len(path) > max_length:
                return
            
            if current == target:
                all_paths.append(path.copy())
                return
            
            visited.add(current)
            
            for neighbor, _ in self.graph.get_neighbors(current):
                if neighbor not in visited:
                    path.append(neighbor)
                    dfs_paths(neighbor, target, path, visited.copy())
                    path.pop()
        
        dfs_paths(start, end, [start], set())
        return all_paths
    
    # Breadth-First Search Implementations
    
    def bfs(self, start: Any, visit_callback: Optional[Callable] = None) -> List[Any]:
        """
        Breadth-First Search using queue.
        
        Time Complexity: O(V + E)
        Space Complexity: O(V) - for queue and visited set
        
        Args:
            start: Starting vertex
            visit_callback: Optional callback function called for each vertex
        
        Returns:
            List of vertices in BFS order
        """
        if start not in self.graph.get_vertices():
            return []
        
        visited = set()
        queue = deque([start])
        result = []
        
        visited.add(start)
        
        while queue:
            vertex = queue.popleft()
            result.append(vertex)
            
            if visit_callback:
                visit_callback(vertex)
            
            # Add unvisited neighbors to queue
            for neighbor, _ in self.graph.get_neighbors(vertex):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)
        
        return result
    
    def bfs_shortest_path(self, start: Any, end: Any) -> Optional[List[Any]]:
        """
        Find shortest path between start and end vertices using BFS.
        
        Args:
            start: Starting vertex
            end: Target vertex
        
        Returns:
            Shortest path as list of vertices, or None if no path exists
        """
        if start not in self.graph.get_vertices() or end not in self.graph.get_vertices():
            return None
        
        if start == end:
            return [start]
        
        visited = set()
        queue = deque([(start, [start])])
        visited.add(start)
        
        while queue:
            current_vertex, path = queue.popleft()
            
            for neighbor, _ in self.graph.get_neighbors(current_vertex):
                if neighbor not in visited:
                    new_path = path + [neighbor]
                    
                    if neighbor == end:
                        return new_path
                    
                    visited.add(neighbor)
                    queue.append((neighbor, new_path))
        
        return None  # No path found
    
    def bfs_level_order(self, start: Any) -> Dict[int, List[Any]]:
        """
        BFS with level information.
        
        Args:
            start: Starting vertex
        
        Returns:
            Dictionary mapping level to list of vertices at that level
        """
        if start not in self.graph.get_vertices():
            return {}
        
        visited = set()
        queue = deque([(start, 0)])
        levels = defaultdict(list)
        
        visited.add(start)
        
        while queue:
            vertex, level = queue.popleft()
            levels[level].append(vertex)
            
            for neighbor, _ in self.graph.get_neighbors(vertex):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append((neighbor, level + 1))
        
        return dict(levels)
    
    # Connected Components
    
    def find_connected_components(self) -> List[List[Any]]:
        """
        Find all connected components in the graph.
        
        Returns:
            List of connected components, each as a list of vertices
        """
        visited = set()
        components = []
        
        for vertex in self.graph.get_vertices():
            if vertex not in visited:
                # Start DFS from unvisited vertex
                component = self.dfs_recursive(vertex, visited)
                components.append(component)
        
        return components
    
    def is_connected(self) -> bool:
        """
        Check if the graph is connected.
        
        Returns:
            True if graph is connected, False otherwise
        """
        if not self.graph.get_vertices():
            return True
        
        # Start DFS from any vertex
        start_vertex = next(iter(self.graph.get_vertices()))
        visited_count = len(self.dfs_recursive(start_vertex))
        
        return visited_count == len(self.graph.get_vertices())
    
    # Cycle Detection
    
    def has_cycle_undirected(self) -> bool:
        """
        Detect cycle in undirected graph using DFS.
        
        Returns:
            True if cycle exists, False otherwise
        """
        if self.graph.is_directed():
            raise ValueError("This method is for undirected graphs only")
        
        visited = set()
        
        def dfs_cycle_check(vertex: Any, parent: Any) -> bool:
            visited.add(vertex)
            
            for neighbor, _ in self.graph.get_neighbors(vertex):
                if neighbor not in visited:
                    if dfs_cycle_check(neighbor, vertex):
                        return True
                elif neighbor != parent:
                    # Back edge found (cycle detected)
                    return True
            
            return False
        
        # Check each component
        for vertex in self.graph.get_vertices():
            if vertex not in visited:
                if dfs_cycle_check(vertex, None):
                    return True
        
        return False
    
    def has_cycle_directed(self) -> bool:
        """
        Detect cycle in directed graph using DFS.
        
        Returns:
            True if cycle exists, False otherwise
        """
        if not self.graph.is_directed():
            raise ValueError("This method is for directed graphs only")
        
        WHITE, GRAY, BLACK = 0, 1, 2
        color = {vertex: WHITE for vertex in self.graph.get_vertices()}
        
        def dfs_cycle_check(vertex: Any) -> bool:
            color[vertex] = GRAY
            
            for neighbor, _ in self.graph.get_neighbors(vertex):
                if color[neighbor] == GRAY:
                    # Back edge found (cycle detected)
                    return True
                elif color[neighbor] == WHITE and dfs_cycle_check(neighbor):
                    return True
            
            color[vertex] = BLACK
            return False
        
        # Check each unvisited vertex
        for vertex in self.graph.get_vertices():
            if color[vertex] == WHITE:
                if dfs_cycle_check(vertex):
                    return True
        
        return False
    
    # Topological Sort (for directed acyclic graphs)
    
    def topological_sort_dfs(self) -> Optional[List[Any]]:
        """
        Perform topological sort using DFS.
        
        Returns:
            Topologically sorted list of vertices, or None if graph has cycle
        """
        if not self.graph.is_directed():
            raise ValueError("Topological sort is only for directed graphs")
        
        if self.has_cycle_directed():
            return None  # Cannot perform topological sort on cyclic graph
        
        visited = set()
        stack = []
        
        def dfs_topological(vertex: Any):
            visited.add(vertex)
            
            for neighbor, _ in self.graph.get_neighbors(vertex):
                if neighbor not in visited:
                    dfs_topological(neighbor)
            
            stack.append(vertex)
        
        # Visit all vertices
        for vertex in self.graph.get_vertices():
            if vertex not in visited:
                dfs_topological(vertex)
        
        return stack[::-1]  # Reverse the stack
    
    def topological_sort_bfs(self) -> Optional[List[Any]]:
        """
        Perform topological sort using BFS (Kahn's algorithm).
        
        Returns:
            Topologically sorted list of vertices, or None if graph has cycle
        """
        if not self.graph.is_directed():
            raise ValueError("Topological sort is only for directed graphs")
        
        # Calculate in-degree for each vertex
        in_degree = {vertex: 0 for vertex in self.graph.get_vertices()}
        
        for vertex in self.graph.get_vertices():
            for neighbor, _ in self.graph.get_neighbors(vertex):
                in_degree[neighbor] += 1
        
        # Find vertices with no incoming edges
        queue = deque([vertex for vertex in self.graph.get_vertices() if in_degree[vertex] == 0])
        result = []
        
        while queue:
            vertex = queue.popleft()
            result.append(vertex)
            
            # Reduce in-degree of neighbors
            for neighbor, _ in self.graph.get_neighbors(vertex):
                in_degree[neighbor] -= 1
                if in_degree[neighbor] == 0:
                    queue.append(neighbor)
        
        # Check if all vertices are included (no cycle)
        if len(result) != len(self.graph.get_vertices()):
            return None  # Graph has cycle
        
        return result

def analyze_performance():
    """Analyze performance of DFS and BFS algorithms."""
    import random
    
    print("DFS/BFS PERFORMANCE ANALYSIS")
    print("=" * 40)
    
    # Test with different graph sizes
    sizes = [100, 500, 1000, 2000]
    
    for size in sizes:
        print(f"\nTesting with {size} vertices:")
        
        # Create random graph
        graph = AdjacencyListGraph(directed=False)
        vertices = list(range(size))
        
        # Add random edges (sparse graph)
        num_edges = size * 2
        for _ in range(num_edges):
            source = random.randint(0, size - 1)
            dest = random.randint(0, size - 1)
            if source != dest:
                graph.add_edge(source, dest)
        
        traversal = GraphTraversal(graph)
        start_vertex = 0
        
        # Test DFS Recursive
        start_time = time.time()
        dfs_recursive_result = traversal.dfs_recursive(start_vertex)
        dfs_recursive_time = time.time() - start_time
        
        # Test DFS Iterative
        start_time = time.time()
        dfs_iterative_result = traversal.dfs_iterative(start_vertex)
        dfs_iterative_time = time.time() - start_time
        
        # Test BFS
        start_time = time.time()
        bfs_result = traversal.bfs(start_vertex)
        bfs_time = time.time() - start_time
        
        print(f"  DFS Recursive: {dfs_recursive_time:.4f}s ({len(dfs_recursive_result)} vertices)")
        print(f"  DFS Iterative: {dfs_iterative_time:.4f}s ({len(dfs_iterative_result)} vertices)")
        print(f"  BFS:           {bfs_time:.4f}s ({len(bfs_result)} vertices)")

if __name__ == "__main__":
    print("GRAPH TRAVERSAL DEMONSTRATION")
    print("=" * 50)
    
    # Create sample graph
    graph = AdjacencyListGraph(directed=False)
    
    # Add edges to create a connected graph
    edges = [
        ('A', 'B'), ('A', 'C'), ('B', 'D'), ('B', 'E'),
        ('C', 'F'), ('E', 'F'), ('D', 'G'), ('F', 'G')
    ]
    
    for source, dest in edges:
        graph.add_edge(source, dest)
    
    print("Sample Graph:")
    print(graph)
    
    traversal = GraphTraversal(graph)
    
    # DFS Demonstrations
    print("\n1. DEPTH-FIRST SEARCH (DFS)")
    print("-" * 35)
    
    print("DFS Recursive from A:")
    dfs_recursive = traversal.dfs_recursive('A')
    print(f"Traversal order: {dfs_recursive}")
    
    print("\nDFS Iterative from A:")
    dfs_iterative = traversal.dfs_iterative('A')
    print(f"Traversal order: {dfs_iterative}")
    
    # Find all paths
    print("\nAll paths from A to G:")
    all_paths = traversal.dfs_all_paths('A', 'G', max_length=6)
    for i, path in enumerate(all_paths, 1):
        print(f"  Path {i}: {' -> '.join(path)}")
    
    # BFS Demonstrations
    print("\n2. BREADTH-FIRST SEARCH (BFS)")
    print("-" * 35)
    
    print("BFS from A:")
    bfs_result = traversal.bfs('A')
    print(f"Traversal order: {bfs_result}")
    
    # Shortest path
    print("\nShortest path from A to G:")
    shortest_path = traversal.bfs_shortest_path('A', 'G')
    if shortest_path:
        print(f"Path: {' -> '.join(shortest_path)}")
        print(f"Length: {len(shortest_path) - 1} edges")
    else:
        print("No path found")
    
    # Level order
    print("\nBFS Level Order from A:")
    levels = traversal.bfs_level_order('A')
    for level, vertices in levels.items():
        print(f"  Level {level}: {vertices}")
    
    # Connected Components
    print("\n3. CONNECTED COMPONENTS")
    print("-" * 25)
    
    components = traversal.find_connected_components()
    print(f"Number of connected components: {len(components)}")
    for i, component in enumerate(components, 1):
        print(f"  Component {i}: {component}")
    
    print(f"Is graph connected: {traversal.is_connected()}")
    
    # Cycle Detection
    print("\n4. CYCLE DETECTION")
    print("-" * 20)
    
    print(f"Has cycle (undirected): {traversal.has_cycle_undirected()}")
    
    # Create directed graph for cycle detection and topological sort
    directed_graph = AdjacencyListGraph(directed=True)
    directed_edges = [
        ('A', 'B'), ('A', 'C'), ('B', 'D'), ('C', 'D'),
        ('D', 'E'), ('B', 'E')
    ]
    
    for source, dest in directed_edges:
        directed_graph.add_edge(source, dest)
    
    directed_traversal = GraphTraversal(directed_graph)
    
    print(f"Has cycle (directed): {directed_traversal.has_cycle_directed()}")
    
    # Topological Sort
    print("\n5. TOPOLOGICAL SORT")
    print("-" * 20)
    
    print("Directed Graph:")
    print(directed_graph)
    
    topo_sort_dfs = directed_traversal.topological_sort_dfs()
    topo_sort_bfs = directed_traversal.topological_sort_bfs()
    
    if topo_sort_dfs:
        print(f"Topological Sort (DFS): {topo_sort_dfs}")
    else:
        print("Cannot perform topological sort (graph has cycle)")
    
    if topo_sort_bfs:
        print(f"Topological Sort (BFS): {topo_sort_bfs}")
    else:
        print("Cannot perform topological sort (graph has cycle)")
    
    # Add cycle to directed graph
    directed_graph.add_edge('E', 'A')  # Creates cycle
    print("\nAfter adding cycle (E -> A):")
    
    directed_traversal_cyclic = GraphTraversal(directed_graph)
    print(f"Has cycle: {directed_traversal_cyclic.has_cycle_directed()}")
    
    topo_sort_cyclic = directed_traversal_cyclic.topological_sort_dfs()
    if topo_sort_cyclic:
        print(f"Topological Sort: {topo_sort_cyclic}")
    else:
        print("Cannot perform topological sort (graph has cycle)")
    
    # Performance Analysis
    print("\n6. PERFORMANCE ANALYSIS")
    print("-" * 25)
    analyze_performance()
    
    print("\nGraph traversal demonstration completed!")
