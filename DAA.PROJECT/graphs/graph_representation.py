"""
Graph Representation and Basic Operations
Different ways to represent graphs and basic graph operations.
"""

from typing import Dict, List, Set, Optional, Tuple, Any
from collections import defaultdict, deque
import time

class AdjacencyListGraph:
    """
    Graph representation using adjacency list.
    Efficient for sparse graphs.
    
    Space Complexity: O(V + E)
    """
    
    def __init__(self, directed: bool = False):
        self.graph: Dict[Any, List[Tuple[Any, float]]] = defaultdict(list)
        self.directed = directed
        self.vertices: Set[Any] = set()
        self.edge_count = 0
    
    def add_vertex(self, vertex: Any) -> None:
        """Add a vertex to the graph."""
        if vertex not in self.vertices:
            self.vertices.add(vertex)
            self.graph[vertex] = []
    
    def add_edge(self, source: Any, destination: Any, weight: float = 1.0) -> None:
        """
        Add an edge to the graph.
        
        Args:
            source: Source vertex
            destination: Destination vertex
            weight: Edge weight (default 1.0)
        """
        # Add vertices if they don't exist
        self.add_vertex(source)
        self.add_vertex(destination)
        
        # Add edge
        self.graph[source].append((destination, weight))
        self.edge_count += 1
        
        # If undirected, add reverse edge
        if not self.directed:
            self.graph[destination].append((source, weight))
    
    def remove_vertex(self, vertex: Any) -> bool:
        """
        Remove a vertex and all its edges.
        
        Args:
            vertex: Vertex to remove
        
        Returns:
            True if vertex was removed, False if not found
        """
        if vertex not in self.vertices:
            return False
        
        # Remove all edges to this vertex
        for v in self.vertices:
            if v != vertex:
                self.graph[v] = [(dest, weight) for dest, weight in self.graph[v] if dest != vertex]
        
        # Remove the vertex
        self.vertices.remove(vertex)
        del self.graph[vertex]
        
        return True
    
    def remove_edge(self, source: Any, destination: Any) -> bool:
        """
        Remove an edge from the graph.
        
        Args:
            source: Source vertex
            destination: Destination vertex
        
        Returns:
            True if edge was removed, False if not found
        """
        if source not in self.vertices or destination not in self.vertices:
            return False
        
        # Remove edge from source to destination
        original_length = len(self.graph[source])
        self.graph[source] = [(dest, weight) for dest, weight in self.graph[source] if dest != destination]
        
        if len(self.graph[source]) == original_length:
            return False  # Edge not found
        
        self.edge_count -= 1
        
        # If undirected, remove reverse edge
        if not self.directed:
            self.graph[destination] = [(dest, weight) for dest, weight in self.graph[destination] if dest != source]
        
        return True
    
    def has_edge(self, source: Any, destination: Any) -> bool:
        """
        Check if an edge exists.
        
        Args:
            source: Source vertex
            destination: Destination vertex
        
        Returns:
            True if edge exists, False otherwise
        """
        if source not in self.vertices:
            return False
        
        return any(dest == destination for dest, _ in self.graph[source])
    
    def get_neighbors(self, vertex: Any) -> List[Tuple[Any, float]]:
        """
        Get neighbors of a vertex.
        
        Args:
            vertex: Vertex to get neighbors for
        
        Returns:
            List of (neighbor, weight) tuples
        """
        return self.graph.get(vertex, []).copy()
    
    def get_vertices(self) -> Set[Any]:
        """Get all vertices in the graph."""
        return self.vertices.copy()
    
    def get_edge_count(self) -> int:
        """Get the number of edges."""
        return self.edge_count
    
    def get_vertex_count(self) -> int:
        """Get the number of vertices."""
        return len(self.vertices)
    
    def is_directed(self) -> bool:
        """Check if graph is directed."""
        return self.directed
    
    def to_adjacency_matrix(self) -> Tuple[List[List[float]], Dict[Any, int]]:
        """
        Convert to adjacency matrix representation.
        
        Returns:
            Tuple of (matrix, vertex_to_index_mapping)
        """
        vertex_list = list(self.vertices)
        vertex_to_index = {v: i for i, v in enumerate(vertex_list)}
        n = len(vertex_list)
        
        # Initialize matrix with infinity (no edge)
        matrix = [[float('inf')] * n for _ in range(n)]
        
        # Set diagonal to 0 (distance from vertex to itself)
        for i in range(n):
            matrix[i][i] = 0
        
        # Fill in edges
        for source in self.vertices:
            source_idx = vertex_to_index[source]
            for destination, weight in self.graph[source]:
                dest_idx = vertex_to_index[destination]
                matrix[source_idx][dest_idx] = weight
        
        return matrix, vertex_to_index
    
    def __str__(self) -> str:
        """String representation of the graph."""
        result = f"Graph ({'Directed' if self.directed else 'Undirected'}):\n"
        result += f"Vertices: {len(self.vertices)}, Edges: {self.edge_count}\n"
        
        for vertex in sorted(self.vertices):
            neighbors = [f"{dest}({weight})" for dest, weight in self.graph[vertex]]
            result += f"{vertex}: {neighbors}\n"
        
        return result

class AdjacencyMatrixGraph:
    """
    Graph representation using adjacency matrix.
    Efficient for dense graphs and when frequent edge queries are needed.
    
    Space Complexity: O(V²)
    """
    
    def __init__(self, vertices: List[Any], directed: bool = False):
        self.vertices = vertices.copy()
        self.directed = directed
        self.vertex_to_index = {v: i for i, v in enumerate(vertices)}
        self.n = len(vertices)
        
        # Initialize matrix with infinity (no edge)
        self.matrix = [[float('inf')] * self.n for _ in range(self.n)]
        
        # Set diagonal to 0 (distance from vertex to itself)
        for i in range(self.n):
            self.matrix[i][i] = 0
        
        self.edge_count = 0
    
    def add_edge(self, source: Any, destination: Any, weight: float = 1.0) -> bool:
        """
        Add an edge to the graph.
        
        Args:
            source: Source vertex
            destination: Destination vertex
            weight: Edge weight (default 1.0)
        
        Returns:
            True if edge was added, False if vertices don't exist
        """
        if source not in self.vertex_to_index or destination not in self.vertex_to_index:
            return False
        
        source_idx = self.vertex_to_index[source]
        dest_idx = self.vertex_to_index[destination]
        
        # Add edge if it doesn't exist
        if self.matrix[source_idx][dest_idx] == float('inf'):
            self.edge_count += 1
        
        self.matrix[source_idx][dest_idx] = weight
        
        # If undirected, add reverse edge
        if not self.directed:
            self.matrix[dest_idx][source_idx] = weight
        
        return True
    
    def remove_edge(self, source: Any, destination: Any) -> bool:
        """
        Remove an edge from the graph.
        
        Args:
            source: Source vertex
            destination: Destination vertex
        
        Returns:
            True if edge was removed, False if not found
        """
        if source not in self.vertex_to_index or destination not in self.vertex_to_index:
            return False
        
        source_idx = self.vertex_to_index[source]
        dest_idx = self.vertex_to_index[destination]
        
        if self.matrix[source_idx][dest_idx] == float('inf'):
            return False  # Edge doesn't exist
        
        self.matrix[source_idx][dest_idx] = float('inf')
        self.edge_count -= 1
        
        # If undirected, remove reverse edge
        if not self.directed:
            self.matrix[dest_idx][source_idx] = float('inf')
        
        return True
    
    def has_edge(self, source: Any, destination: Any) -> bool:
        """
        Check if an edge exists.
        
        Args:
            source: Source vertex
            destination: Destination vertex
        
        Returns:
            True if edge exists, False otherwise
        """
        if source not in self.vertex_to_index or destination not in self.vertex_to_index:
            return False
        
        source_idx = self.vertex_to_index[source]
        dest_idx = self.vertex_to_index[destination]
        
        return self.matrix[source_idx][dest_idx] != float('inf')
    
    def get_edge_weight(self, source: Any, destination: Any) -> Optional[float]:
        """
        Get the weight of an edge.
        
        Args:
            source: Source vertex
            destination: Destination vertex
        
        Returns:
            Edge weight or None if edge doesn't exist
        """
        if not self.has_edge(source, destination):
            return None
        
        source_idx = self.vertex_to_index[source]
        dest_idx = self.vertex_to_index[destination]
        
        return self.matrix[source_idx][dest_idx]
    
    def get_neighbors(self, vertex: Any) -> List[Tuple[Any, float]]:
        """
        Get neighbors of a vertex.
        
        Args:
            vertex: Vertex to get neighbors for
        
        Returns:
            List of (neighbor, weight) tuples
        """
        if vertex not in self.vertex_to_index:
            return []
        
        vertex_idx = self.vertex_to_index[vertex]
        neighbors = []
        
        for i, weight in enumerate(self.matrix[vertex_idx]):
            if weight != float('inf') and i != vertex_idx:
                neighbors.append((self.vertices[i], weight))
        
        return neighbors
    
    def get_vertices(self) -> List[Any]:
        """Get all vertices in the graph."""
        return self.vertices.copy()
    
    def get_edge_count(self) -> int:
        """Get the number of edges."""
        return self.edge_count
    
    def get_vertex_count(self) -> int:
        """Get the number of vertices."""
        return self.n
    
    def is_directed(self) -> bool:
        """Check if graph is directed."""
        return self.directed
    
    def get_matrix(self) -> List[List[float]]:
        """Get the adjacency matrix."""
        return [row.copy() for row in self.matrix]
    
    def __str__(self) -> str:
        """String representation of the graph."""
        result = f"Graph ({'Directed' if self.directed else 'Undirected'}) - Adjacency Matrix:\n"
        result += f"Vertices: {self.n}, Edges: {self.edge_count}\n\n"
        
        # Header
        result += "     "
        for v in self.vertices:
            result += f"{str(v):>6}"
        result += "\n"
        
        # Matrix rows
        for i, vertex in enumerate(self.vertices):
            result += f"{str(vertex):>4} "
            for j in range(self.n):
                weight = self.matrix[i][j]
                if weight == float('inf'):
                    result += f"{'∞':>6}"
                elif weight == 0 and i != j:
                    result += f"{'0':>6}"
                else:
                    result += f"{weight:>6.1f}"
            result += "\n"
        
        return result

class EdgeListGraph:
    """
    Graph representation using edge list.
    Simple representation, good for algorithms that process edges.
    
    Space Complexity: O(E)
    """
    
    def __init__(self, directed: bool = False):
        self.edges: List[Tuple[Any, Any, float]] = []
        self.directed = directed
        self.vertices: Set[Any] = set()
    
    def add_edge(self, source: Any, destination: Any, weight: float = 1.0) -> None:
        """
        Add an edge to the graph.
        
        Args:
            source: Source vertex
            destination: Destination vertex
            weight: Edge weight (default 1.0)
        """
        self.edges.append((source, destination, weight))
        self.vertices.add(source)
        self.vertices.add(destination)
        
        # If undirected, add reverse edge
        if not self.directed:
            self.edges.append((destination, source, weight))
    
    def get_edges(self) -> List[Tuple[Any, Any, float]]:
        """Get all edges in the graph."""
        return self.edges.copy()
    
    def get_vertices(self) -> Set[Any]:
        """Get all vertices in the graph."""
        return self.vertices.copy()
    
    def get_edge_count(self) -> int:
        """Get the number of edges."""
        return len(self.edges) // (2 if not self.directed else 1)
    
    def get_vertex_count(self) -> int:
        """Get the number of vertices."""
        return len(self.vertices)
    
    def is_directed(self) -> bool:
        """Check if graph is directed."""
        return self.directed
    
    def to_adjacency_list(self) -> AdjacencyListGraph:
        """Convert to adjacency list representation."""
        adj_list_graph = AdjacencyListGraph(self.directed)
        
        processed_edges = set()
        for source, destination, weight in self.edges:
            edge_key = (source, destination) if self.directed else tuple(sorted([source, destination]))
            
            if edge_key not in processed_edges:
                adj_list_graph.add_edge(source, destination, weight)
                processed_edges.add(edge_key)
        
        return adj_list_graph
    
    def __str__(self) -> str:
        """String representation of the graph."""
        result = f"Graph ({'Directed' if self.directed else 'Undirected'}) - Edge List:\n"
        result += f"Vertices: {len(self.vertices)}, Edges: {self.get_edge_count()}\n\n"
        
        displayed_edges = set()
        for source, destination, weight in self.edges:
            edge_key = (source, destination) if self.directed else tuple(sorted([source, destination]))
            
            if edge_key not in displayed_edges:
                if self.directed:
                    result += f"{source} -> {destination} (weight: {weight})\n"
                else:
                    result += f"{source} -- {destination} (weight: {weight})\n"
                displayed_edges.add(edge_key)
        
        return result

def compare_representations():
    """Compare different graph representations."""
    print("GRAPH REPRESENTATION COMPARISON")
    print("=" * 50)
    
    # Create sample graphs
    vertices = ['A', 'B', 'C', 'D', 'E']
    edges = [
        ('A', 'B', 2), ('A', 'C', 3), ('B', 'D', 4),
        ('C', 'D', 1), ('C', 'E', 5), ('D', 'E', 2)
    ]
    
    # Adjacency List
    adj_list = AdjacencyListGraph(directed=False)
    for source, dest, weight in edges:
        adj_list.add_edge(source, dest, weight)
    
    # Adjacency Matrix
    adj_matrix = AdjacencyMatrixGraph(vertices, directed=False)
    for source, dest, weight in edges:
        adj_matrix.add_edge(source, dest, weight)
    
    # Edge List
    edge_list = EdgeListGraph(directed=False)
    for source, dest, weight in edges:
        edge_list.add_edge(source, dest, weight)
    
    print("1. ADJACENCY LIST")
    print("-" * 20)
    print(adj_list)
    
    print("2. ADJACENCY MATRIX")
    print("-" * 20)
    print(adj_matrix)
    
    print("3. EDGE LIST")
    print("-" * 15)
    print(edge_list)
    
    # Performance comparison
    print("4. PERFORMANCE COMPARISON")
    print("-" * 30)
    
    import random
    
    # Test with larger graph
    n_vertices = 1000
    n_edges = 5000
    
    vertices_large = list(range(n_vertices))
    
    # Generate random edges
    edges_large = []
    for _ in range(n_edges):
        source = random.randint(0, n_vertices - 1)
        dest = random.randint(0, n_vertices - 1)
        if source != dest:
            weight = random.uniform(1, 10)
            edges_large.append((source, dest, weight))
    
    # Time adjacency list creation
    start_time = time.time()
    adj_list_large = AdjacencyListGraph(directed=False)
    for source, dest, weight in edges_large:
        adj_list_large.add_edge(source, dest, weight)
    adj_list_time = time.time() - start_time
    
    # Time adjacency matrix creation
    start_time = time.time()
    adj_matrix_large = AdjacencyMatrixGraph(vertices_large, directed=False)
    for source, dest, weight in edges_large:
        adj_matrix_large.add_edge(source, dest, weight)
    adj_matrix_time = time.time() - start_time
    
    # Time edge list creation
    start_time = time.time()
    edge_list_large = EdgeListGraph(directed=False)
    for source, dest, weight in edges_large:
        edge_list_large.add_edge(source, dest, weight)
    edge_list_time = time.time() - start_time
    
    print(f"Graph creation time ({n_vertices} vertices, {n_edges} edges):")
    print(f"Adjacency List:   {adj_list_time:.4f} seconds")
    print(f"Adjacency Matrix: {adj_matrix_time:.4f} seconds")
    print(f"Edge List:        {edge_list_time:.4f} seconds")
    
    # Test edge lookup performance
    test_edges = random.sample(edges_large, min(1000, len(edges_large)))
    
    # Adjacency list edge lookup
    start_time = time.time()
    for source, dest, _ in test_edges:
        adj_list_large.has_edge(source, dest)
    adj_list_lookup_time = time.time() - start_time
    
    # Adjacency matrix edge lookup
    start_time = time.time()
    for source, dest, _ in test_edges:
        adj_matrix_large.has_edge(source, dest)
    adj_matrix_lookup_time = time.time() - start_time
    
    print(f"\nEdge lookup time (1000 lookups):")
    print(f"Adjacency List:   {adj_list_lookup_time:.4f} seconds")
    print(f"Adjacency Matrix: {adj_matrix_lookup_time:.4f} seconds")
    
    print("\nSpace Complexity Analysis:")
    print("Adjacency List:   O(V + E) - efficient for sparse graphs")
    print("Adjacency Matrix: O(V²) - efficient for dense graphs")
    print("Edge List:        O(E) - simple but limited operations")

if __name__ == "__main__":
    compare_representations()
