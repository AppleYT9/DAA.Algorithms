"""
Queue Implementation
FIFO (First In, First Out) data structure with various implementations.
"""

from typing import Any, Optional, List, Generic, TypeVar
import time
from collections import deque

T = TypeVar('T')

class ArrayQueue(Generic[T]):
    """
    Queue implementation using Python list (with inefficient dequeue).
    
    Operations:
    - Enqueue: O(1)
    - Dequeue: O(n) - due to list.pop(0)
    - Front: O(1)
    - Size: O(1)
    """
    
    def __init__(self, capacity: Optional[int] = None):
        self._items: List[T] = []
        self._capacity = capacity
    
    def enqueue(self, item: T) -> bool:
        """
        Add an item to the rear of the queue.
        
        Args:
            item: Item to add
        
        Returns:
            True if successful, False if queue is full
        """
        if self._capacity is not None and len(self._items) >= self._capacity:
            return False
        
        self._items.append(item)
        return True
    
    def dequeue(self) -> Optional[T]:
        """
        Remove and return item from the front of the queue.
        
        Returns:
            Front item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        return self._items.pop(0)  # O(n) operation
    
    def front(self) -> Optional[T]:
        """
        Peek at the front item without removing it.
        
        Returns:
            Front item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        return self._items[0]
    
    def rear(self) -> Optional[T]:
        """
        Peek at the rear item without removing it.
        
        Returns:
            Rear item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """Check if queue is empty."""
        return len(self._items) == 0
    
    def is_full(self) -> bool:
        """Check if queue is full."""
        return self._capacity is not None and len(self._items) >= self._capacity
    
    def size(self) -> int:
        """Get the size of the queue."""
        return len(self._items)
    
    def clear(self) -> None:
        """Clear all items from the queue."""
        self._items.clear()
    
    def to_list(self) -> List[T]:
        """Convert queue to list (front to rear)."""
        return self._items.copy()
    
    def __str__(self) -> str:
        """String representation of the queue."""
        if self.is_empty():
            return "Queue: []"
        
        return f"Queue: front -> [{' '.join(str(item) for item in self._items)}] <- rear"
    
    def __len__(self) -> int:
        """Return the size of the queue."""
        return len(self._items)

class CircularArrayQueue(Generic[T]):
    """
    Queue implementation using circular array for efficient operations.
    
    Operations:
    - Enqueue: O(1)
    - Dequeue: O(1)
    - Front: O(1)
    - Size: O(1)
    """
    
    def __init__(self, capacity: int = 10):
        self._capacity = capacity
        self._items: List[Optional[T]] = [None] * capacity
        self._front = 0
        self._rear = -1
        self._size = 0
    
    def enqueue(self, item: T) -> bool:
        """
        Add an item to the rear of the queue.
        
        Args:
            item: Item to add
        
        Returns:
            True if successful, False if queue is full
        """
        if self.is_full():
            return False
        
        self._rear = (self._rear + 1) % self._capacity
        self._items[self._rear] = item
        self._size += 1
        return True
    
    def dequeue(self) -> Optional[T]:
        """
        Remove and return item from the front of the queue.
        
        Returns:
            Front item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        item = self._items[self._front]
        self._items[self._front] = None  # Help garbage collection
        self._front = (self._front + 1) % self._capacity
        self._size -= 1
        
        return item
    
    def front(self) -> Optional[T]:
        """
        Peek at the front item without removing it.
        
        Returns:
            Front item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        return self._items[self._front]
    
    def rear(self) -> Optional[T]:
        """
        Peek at the rear item without removing it.
        
        Returns:
            Rear item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        return self._items[self._rear]
    
    def is_empty(self) -> bool:
        """Check if queue is empty."""
        return self._size == 0
    
    def is_full(self) -> bool:
        """Check if queue is full."""
        return self._size == self._capacity
    
    def size(self) -> int:
        """Get the size of the queue."""
        return self._size
    
    def clear(self) -> None:
        """Clear all items from the queue."""
        self._items = [None] * self._capacity
        self._front = 0
        self._rear = -1
        self._size = 0
    
    def to_list(self) -> List[T]:
        """Convert queue to list (front to rear)."""
        if self.is_empty():
            return []
        
        result = []
        index = self._front
        for _ in range(self._size):
            result.append(self._items[index])
            index = (index + 1) % self._capacity
        
        return result
    
    def __str__(self) -> str:
        """String representation of the queue."""
        if self.is_empty():
            return "Queue: []"
        
        items = self.to_list()
        return f"Queue: front -> [{' '.join(str(item) for item in items)}] <- rear"
    
    def __len__(self) -> int:
        """Return the size of the queue."""
        return self._size

class ListNode:
    """Node for linked list implementation."""
    
    def __init__(self, data: T):
        self.data = data
        self.next: Optional['ListNode'] = None

class LinkedQueue(Generic[T]):
    """
    Queue implementation using linked list.
    
    Operations:
    - Enqueue: O(1)
    - Dequeue: O(1)
    - Front: O(1)
    - Size: O(1)
    """
    
    def __init__(self):
        self._front: Optional[ListNode] = None
        self._rear: Optional[ListNode] = None
        self._size = 0
    
    def enqueue(self, item: T) -> bool:
        """
        Add an item to the rear of the queue.
        
        Args:
            item: Item to add
        
        Returns:
            Always True (no capacity limit)
        """
        new_node = ListNode(item)
        
        if self.is_empty():
            self._front = self._rear = new_node
        else:
            self._rear.next = new_node
            self._rear = new_node
        
        self._size += 1
        return True
    
    def dequeue(self) -> Optional[T]:
        """
        Remove and return item from the front of the queue.
        
        Returns:
            Front item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        data = self._front.data
        self._front = self._front.next
        
        if self._front is None:  # Queue became empty
            self._rear = None
        
        self._size -= 1
        return data
    
    def front(self) -> Optional[T]:
        """
        Peek at the front item without removing it.
        
        Returns:
            Front item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        return self._front.data
    
    def rear(self) -> Optional[T]:
        """
        Peek at the rear item without removing it.
        
        Returns:
            Rear item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        return self._rear.data
    
    def is_empty(self) -> bool:
        """Check if queue is empty."""
        return self._front is None
    
    def size(self) -> int:
        """Get the size of the queue."""
        return self._size
    
    def clear(self) -> None:
        """Clear all items from the queue."""
        self._front = self._rear = None
        self._size = 0
    
    def to_list(self) -> List[T]:
        """Convert queue to list (front to rear)."""
        result = []
        current = self._front
        
        while current:
            result.append(current.data)
            current = current.next
        
        return result
    
    def __str__(self) -> str:
        """String representation of the queue."""
        if self.is_empty():
            return "Queue: []"
        
        items = self.to_list()
        return f"Queue: front -> [{' '.join(str(item) for item in items)}] <- rear"
    
    def __len__(self) -> int:
        """Return the size of the queue."""
        return self._size

class DequeQueue(Generic[T]):
    """
    Queue implementation using collections.deque.
    Optimized for performance.
    
    Operations:
    - Enqueue: O(1)
    - Dequeue: O(1)
    - Front: O(1)
    - Size: O(1)
    """
    
    def __init__(self):
        self._items: deque = deque()
    
    def enqueue(self, item: T) -> bool:
        """
        Add an item to the rear of the queue.
        
        Args:
            item: Item to add
        
        Returns:
            Always True
        """
        self._items.append(item)
        return True
    
    def dequeue(self) -> Optional[T]:
        """
        Remove and return item from the front of the queue.
        
        Returns:
            Front item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        return self._items.popleft()
    
    def front(self) -> Optional[T]:
        """
        Peek at the front item without removing it.
        
        Returns:
            Front item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        return self._items[0]
    
    def rear(self) -> Optional[T]:
        """
        Peek at the rear item without removing it.
        
        Returns:
            Rear item or None if queue is empty
        """
        if self.is_empty():
            return None
        
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """Check if queue is empty."""
        return len(self._items) == 0
    
    def size(self) -> int:
        """Get the size of the queue."""
        return len(self._items)
    
    def clear(self) -> None:
        """Clear all items from the queue."""
        self._items.clear()
    
    def to_list(self) -> List[T]:
        """Convert queue to list (front to rear)."""
        return list(self._items)
    
    def __str__(self) -> str:
        """String representation of the queue."""
        if self.is_empty():
            return "Queue: []"
        
        return f"Queue: front -> [{' '.join(str(item) for item in self._items)}] <- rear"
    
    def __len__(self) -> int:
        """Return the size of the queue."""
        return len(self._items)

class PriorityQueue(Generic[T]):
    """
    Priority Queue implementation using heap.
    Items with lower priority values have higher priority.
    """
    
    def __init__(self):
        self._heap: List[tuple] = []  # (priority, item)
        self._index = 0  # For stable ordering
    
    def enqueue(self, item: T, priority: float) -> bool:
        """
        Add an item with given priority.
        
        Args:
            item: Item to add
            priority: Priority value (lower = higher priority)
        
        Returns:
            Always True
        """
        import heapq
        heapq.heappush(self._heap, (priority, self._index, item))
        self._index += 1
        return True
    
    def dequeue(self) -> Optional[T]:
        """
        Remove and return highest priority item.
        
        Returns:
            Highest priority item or None if empty
        """
        if self.is_empty():
            return None
        
        import heapq
        _, _, item = heapq.heappop(self._heap)
        return item
    
    def front(self) -> Optional[T]:
        """
        Peek at highest priority item.
        
        Returns:
            Highest priority item or None if empty
        """
        if self.is_empty():
            return None
        
        return self._heap[0][2]
    
    def is_empty(self) -> bool:
        """Check if queue is empty."""
        return len(self._heap) == 0
    
    def size(self) -> int:
        """Get the size of the queue."""
        return len(self._heap)
    
    def clear(self) -> None:
        """Clear all items from the queue."""
        self._heap.clear()
        self._index = 0
    
    def __str__(self) -> str:
        """String representation of the priority queue."""
        if self.is_empty():
            return "PriorityQueue: []"
        
        items = sorted(self._heap)
        item_strs = [f"({priority}, {item})" for priority, _, item in items]
        return f"PriorityQueue: [{', '.join(item_strs)}]"
    
    def __len__(self) -> int:
        """Return the size of the queue."""
        return len(self._heap)

class QueueApplications:
    """Common queue applications and algorithms."""
    
    @staticmethod
    def breadth_first_search(graph: dict, start: Any) -> List[Any]:
        """
        Perform BFS traversal of a graph.
        
        Args:
            graph: Adjacency list representation
            start: Starting node
        
        Returns:
            List of nodes in BFS order
        """
        visited = set()
        queue = DequeQueue()
        result = []
        
        queue.enqueue(start)
        visited.add(start)
        
        while not queue.is_empty():
            node = queue.dequeue()
            result.append(node)
            
            for neighbor in graph.get(node, []):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.enqueue(neighbor)
        
        return result
    
    @staticmethod
    def level_order_traversal(root) -> List[List[Any]]:
        """
        Level order traversal of binary tree.
        
        Args:
            root: Root of binary tree
        
        Returns:
            List of levels, each containing node values
        """
        if not root:
            return []
        
        queue = DequeQueue()
        queue.enqueue(root)
        result = []
        
        while not queue.is_empty():
            level_size = queue.size()
            level = []
            
            for _ in range(level_size):
                node = queue.dequeue()
                level.append(node.data if hasattr(node, 'data') else node)
                
                if hasattr(node, 'left') and node.left:
                    queue.enqueue(node.left)
                if hasattr(node, 'right') and node.right:
                    queue.enqueue(node.right)
            
            result.append(level)
        
        return result
    
    @staticmethod
    def hot_potato_game(names: List[str], num: int) -> str:
        """
        Simulate hot potato game using queue.
        
        Args:
            names: List of player names
            num: Number to count
        
        Returns:
            Name of the winner
        """
        queue = DequeQueue()
        
        # Add all names to queue
        for name in names:
            queue.enqueue(name)
        
        # Play the game
        while queue.size() > 1:
            # Pass the potato num-1 times
            for _ in range(num - 1):
                queue.enqueue(queue.dequeue())
            
            # Remove the person holding the potato
            queue.dequeue()
        
        return queue.dequeue()
    
    @staticmethod
    def generate_binary_numbers(n: int) -> List[str]:
        """
        Generate binary representations of numbers 1 to n using queue.
        
        Args:
            n: Upper limit
        
        Returns:
            List of binary strings
        """
        if n <= 0:
            return []
        
        queue = DequeQueue()
        result = []
        
        queue.enqueue("1")
        
        for _ in range(n):
            binary = queue.dequeue()
            result.append(binary)
            
            # Generate next binary numbers by appending 0 and 1
            queue.enqueue(binary + "0")
            queue.enqueue(binary + "1")
        
        return result

def analyze_performance():
    """Analyze performance of different queue implementations."""
    import matplotlib.pyplot as plt
    import random
    
    sizes = [1000, 5000, 10000, 20000, 50000]
    
    implementations = {
        'Array Queue': ArrayQueue,
        'Circular Array Queue': lambda: CircularArrayQueue(100000),
        'Linked Queue': LinkedQueue,
        'Deque Queue': DequeQueue
    }
    
    operations = ['Enqueue', 'Dequeue']
    results = {impl: {op: [] for op in operations} for impl in implementations}
    
    print("Queue Performance Analysis")
    print("=" * 50)
    
    for size in sizes:
        print(f"\nTesting with {size} operations:")
        
        for impl_name, impl_factory in implementations.items():
            queue = impl_factory()
            
            # Test Enqueue
            start_time = time.time()
            for i in range(size):
                success = queue.enqueue(random.randint(1, 1000))
                if not success:  # Handle full circular array
                    break
            enqueue_time = time.time() - start_time
            results[impl_name]['Enqueue'].append(enqueue_time)
            
            # Test Dequeue
            start_time = time.time()
            while not queue.is_empty():
                queue.dequeue()
            dequeue_time = time.time() - start_time
            results[impl_name]['Dequeue'].append(dequeue_time)
            
            print(f"{impl_name:20} | Enqueue: {enqueue_time:.4f}s | Dequeue: {dequeue_time:.4f}s")
    
    # Plot results
    fig, axes = plt.subplots(1, 2, figsize=(12, 5))
    
    for i, operation in enumerate(operations):
        for impl_name in implementations:
            if len(results[impl_name][operation]) == len(sizes):  # Only plot complete data
                axes[i].plot(sizes, results[impl_name][operation], 'o-', label=impl_name)
        
        axes[i].set_title(f'{operation} Performance')
        axes[i].set_xlabel('Number of Operations')
        axes[i].set_ylabel('Time (seconds)')
        axes[i].legend()
        axes[i].grid(True)
    
    plt.tight_layout()
    plt.savefig('queue_performance.png')
    plt.show()

if __name__ == "__main__":
    print("QUEUE DEMONSTRATION")
    print("=" * 50)
    
    # Array Queue Demo
    print("\n1. ARRAY QUEUE")
    print("-" * 20)
    
    queue = ArrayQueue()
    
    # Enqueue operations
    print("Enqueuing elements: 1, 2, 3, 4, 5")
    for i in range(1, 6):
        queue.enqueue(i)
    
    print(f"Queue: {queue}")
    print(f"Size: {queue.size()}")
    print(f"Front element: {queue.front()}")
    print(f"Rear element: {queue.rear()}")
    
    # Dequeue operations
    print(f"Dequeue: {queue.dequeue()}")
    print(f"Dequeue: {queue.dequeue()}")
    print(f"Queue after dequeues: {queue}")
    
    # Circular Array Queue Demo
    print("\n2. CIRCULAR ARRAY QUEUE")
    print("-" * 30)
    
    circular_queue = CircularArrayQueue(5)
    
    print("Enqueuing elements: A, B, C, D")
    for char in ['A', 'B', 'C', 'D']:
        circular_queue.enqueue(char)
    
    print(f"Queue: {circular_queue}")
    print(f"Is full: {circular_queue.is_full()}")
    
    print(f"Dequeue: {circular_queue.dequeue()}")
    print("Enqueue: E")
    circular_queue.enqueue('E')
    print(f"Queue after operations: {circular_queue}")
    
    # Linked Queue Demo
    print("\n3. LINKED QUEUE")
    print("-" * 20)
    
    linked_queue = LinkedQueue()
    
    print("Enqueuing elements: X, Y, Z")
    for char in ['X', 'Y', 'Z']:
        linked_queue.enqueue(char)
    
    print(f"Queue: {linked_queue}")
    print(f"Front: {linked_queue.front()}")
    print(f"Rear: {linked_queue.rear()}")
    
    # Priority Queue Demo
    print("\n4. PRIORITY QUEUE")
    print("-" * 25)
    
    pq = PriorityQueue()
    
    # Add tasks with priorities
    tasks = [
        ("Low priority task", 3),
        ("High priority task", 1),
        ("Medium priority task", 2),
        ("Urgent task", 0)
    ]
    
    print("Adding tasks with priorities:")
    for task, priority in tasks:
        pq.enqueue(task, priority)
        print(f"  '{task}' with priority {priority}")
    
    print(f"\nPriority Queue: {pq}")
    
    print("\nProcessing tasks by priority:")
    while not pq.is_empty():
        task = pq.dequeue()
        print(f"  Processing: '{task}'")
    
    # Queue Applications Demo
    print("\n5. QUEUE APPLICATIONS")
    print("-" * 25)
    
    apps = QueueApplications()
    
    # BFS example
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    
    print("Breadth-First Search:")
    bfs_result = apps.breadth_first_search(graph, 'A')
    print(f"BFS traversal from A: {bfs_result}")
    
    # Hot potato game
    print("\nHot Potato Game:")
    players = ["Alice", "Bob", "Charlie", "David", "Eve"]
    winner = apps.hot_potato_game(players, 3)
    print(f"Players: {players}")
    print(f"Count: 3")
    print(f"Winner: {winner}")
    
    # Generate binary numbers
    print("\nBinary Number Generation:")
    binary_nums = apps.generate_binary_numbers(10)
    print(f"Binary representations of 1-10: {binary_nums}")
    
    # Performance comparison
    print("\n6. PERFORMANCE COMPARISON")
    print("-" * 30)
    
    # Quick performance test
    n = 10000
    implementations = {
        'Array': ArrayQueue(),
        'Circular': CircularArrayQueue(n + 100),
        'Linked': LinkedQueue(),
        'Deque': DequeQueue()
    }
    
    for name, queue_impl in implementations.items():
        start_time = time.time()
        
        # Enqueue n elements
        for i in range(n):
            if not queue_impl.enqueue(i):
                break
        
        # Dequeue all elements
        while not queue_impl.is_empty():
            queue_impl.dequeue()
        
        end_time = time.time()
        print(f"{name} Queue: {end_time - start_time:.4f} seconds for {n} enqueue+dequeue operations")
    
    print("\nQueue operations completed successfully!")
    # analyze_performance()  # Uncomment to run detailed performance analysis
