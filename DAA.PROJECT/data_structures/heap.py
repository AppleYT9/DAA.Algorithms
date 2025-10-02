"""
Heap Implementation
Min-Heap and Max-Heap data structures with heap operations.
"""

from typing import Any, List, Optional, Callable
import time

class MinHeap:
    """
    Min-Heap implementation using array.
    
    Properties:
    - Parent is smaller than or equal to children
    - Complete binary tree structure
    
    Operations:
    - Insert: O(log n)
    - Extract Min: O(log n)
    - Peek Min: O(1)
    - Heapify: O(log n)
    - Build Heap: O(n)
    """
    
    def __init__(self, initial_data: Optional[List[Any]] = None):
        self.heap: List[Any] = []
        self.size = 0
        
        if initial_data:
            self.heap = initial_data.copy()
            self.size = len(initial_data)
            self.build_heap()
    
    def parent(self, index: int) -> int:
        """Get parent index."""
        return (index - 1) // 2
    
    def left_child(self, index: int) -> int:
        """Get left child index."""
        return 2 * index + 1
    
    def right_child(self, index: int) -> int:
        """Get right child index."""
        return 2 * index + 2
    
    def has_parent(self, index: int) -> bool:
        """Check if node has parent."""
        return self.parent(index) >= 0
    
    def has_left_child(self, index: int) -> bool:
        """Check if node has left child."""
        return self.left_child(index) < self.size
    
    def has_right_child(self, index: int) -> bool:
        """Check if node has right child."""
        return self.right_child(index) < self.size
    
    def swap(self, index1: int, index2: int) -> None:
        """Swap two elements in the heap."""
        self.heap[index1], self.heap[index2] = self.heap[index2], self.heap[index1]
    
    def insert(self, value: Any) -> None:
        """
        Insert a value into the heap.
        
        Args:
            value: Value to insert
        """
        self.heap.append(value)
        self.size += 1
        self.heapify_up(self.size - 1)
    
    def heapify_up(self, index: int) -> None:
        """
        Maintain heap property by moving element up.
        
        Args:
            index: Index of element to heapify up
        """
        while (self.has_parent(index) and 
               self.heap[self.parent(index)] > self.heap[index]):
            self.swap(index, self.parent(index))
            index = self.parent(index)
    
    def extract_min(self) -> Optional[Any]:
        """
        Extract and return the minimum element.
        
        Returns:
            Minimum element or None if heap is empty
        """
        if self.is_empty():
            return None
        
        if self.size == 1:
            self.size -= 1
            return self.heap.pop()
        
        # Store minimum value
        min_value = self.heap[0]
        
        # Replace root with last element
        self.heap[0] = self.heap.pop()
        self.size -= 1
        
        # Heapify down from root
        self.heapify_down(0)
        
        return min_value
    
    def heapify_down(self, index: int) -> None:
        """
        Maintain heap property by moving element down.
        
        Args:
            index: Index of element to heapify down
        """
        while self.has_left_child(index):
            smaller_child_index = self.left_child(index)
            
            # Check if right child is smaller
            if (self.has_right_child(index) and 
                self.heap[self.right_child(index)] < self.heap[smaller_child_index]):
                smaller_child_index = self.right_child(index)
            
            # If current element is smaller than both children, stop
            if self.heap[index] < self.heap[smaller_child_index]:
                break
            
            # Swap and continue
            self.swap(index, smaller_child_index)
            index = smaller_child_index
    
    def peek_min(self) -> Optional[Any]:
        """
        Peek at the minimum element without removing it.
        
        Returns:
            Minimum element or None if heap is empty
        """
        return self.heap[0] if not self.is_empty() else None
    
    def build_heap(self) -> None:
        """
        Build heap from existing array in O(n) time.
        """
        # Start from last non-leaf node and heapify down
        for i in range(self.size // 2 - 1, -1, -1):
            self.heapify_down(i)
    
    def is_empty(self) -> bool:
        """Check if heap is empty."""
        return self.size == 0
    
    def get_size(self) -> int:
        """Get the size of the heap."""
        return self.size
    
    def to_list(self) -> List[Any]:
        """Convert heap to list."""
        return self.heap[:self.size].copy()
    
    def __len__(self) -> int:
        """Return the size of the heap."""
        return self.size
    
    def __str__(self) -> str:
        """String representation of the heap."""
        return f"MinHeap: {self.heap[:self.size]}"

class MaxHeap:
    """
    Max-Heap implementation using array.
    
    Properties:
    - Parent is greater than or equal to children
    - Complete binary tree structure
    
    Operations:
    - Insert: O(log n)
    - Extract Max: O(log n)
    - Peek Max: O(1)
    - Heapify: O(log n)
    - Build Heap: O(n)
    """
    
    def __init__(self, initial_data: Optional[List[Any]] = None):
        self.heap: List[Any] = []
        self.size = 0
        
        if initial_data:
            self.heap = initial_data.copy()
            self.size = len(initial_data)
            self.build_heap()
    
    def parent(self, index: int) -> int:
        """Get parent index."""
        return (index - 1) // 2
    
    def left_child(self, index: int) -> int:
        """Get left child index."""
        return 2 * index + 1
    
    def right_child(self, index: int) -> int:
        """Get right child index."""
        return 2 * index + 2
    
    def has_parent(self, index: int) -> bool:
        """Check if node has parent."""
        return self.parent(index) >= 0
    
    def has_left_child(self, index: int) -> bool:
        """Check if node has left child."""
        return self.left_child(index) < self.size
    
    def has_right_child(self, index: int) -> bool:
        """Check if node has right child."""
        return self.right_child(index) < self.size
    
    def swap(self, index1: int, index2: int) -> None:
        """Swap two elements in the heap."""
        self.heap[index1], self.heap[index2] = self.heap[index2], self.heap[index1]
    
    def insert(self, value: Any) -> None:
        """
        Insert a value into the heap.
        
        Args:
            value: Value to insert
        """
        self.heap.append(value)
        self.size += 1
        self.heapify_up(self.size - 1)
    
    def heapify_up(self, index: int) -> None:
        """
        Maintain heap property by moving element up.
        
        Args:
            index: Index of element to heapify up
        """
        while (self.has_parent(index) and 
               self.heap[self.parent(index)] < self.heap[index]):
            self.swap(index, self.parent(index))
            index = self.parent(index)
    
    def extract_max(self) -> Optional[Any]:
        """
        Extract and return the maximum element.
        
        Returns:
            Maximum element or None if heap is empty
        """
        if self.is_empty():
            return None
        
        if self.size == 1:
            self.size -= 1
            return self.heap.pop()
        
        # Store maximum value
        max_value = self.heap[0]
        
        # Replace root with last element
        self.heap[0] = self.heap.pop()
        self.size -= 1
        
        # Heapify down from root
        self.heapify_down(0)
        
        return max_value
    
    def heapify_down(self, index: int) -> None:
        """
        Maintain heap property by moving element down.
        
        Args:
            index: Index of element to heapify down
        """
        while self.has_left_child(index):
            larger_child_index = self.left_child(index)
            
            # Check if right child is larger
            if (self.has_right_child(index) and 
                self.heap[self.right_child(index)] > self.heap[larger_child_index]):
                larger_child_index = self.right_child(index)
            
            # If current element is larger than both children, stop
            if self.heap[index] > self.heap[larger_child_index]:
                break
            
            # Swap and continue
            self.swap(index, larger_child_index)
            index = larger_child_index
    
    def peek_max(self) -> Optional[Any]:
        """
        Peek at the maximum element without removing it.
        
        Returns:
            Maximum element or None if heap is empty
        """
        return self.heap[0] if not self.is_empty() else None
    
    def build_heap(self) -> None:
        """
        Build heap from existing array in O(n) time.
        """
        # Start from last non-leaf node and heapify down
        for i in range(self.size // 2 - 1, -1, -1):
            self.heapify_down(i)
    
    def is_empty(self) -> bool:
        """Check if heap is empty."""
        return self.size == 0
    
    def get_size(self) -> int:
        """Get the size of the heap."""
        return self.size
    
    def to_list(self) -> List[Any]:
        """Convert heap to list."""
        return self.heap[:self.size].copy()
    
    def __len__(self) -> int:
        """Return the size of the heap."""
        return self.size
    
    def __str__(self) -> str:
        """String representation of the heap."""
        return f"MaxHeap: {self.heap[:self.size]}"

class HeapSort:
    """Heap Sort implementation using max heap."""
    
    @staticmethod
    def sort(arr: List[Any]) -> List[Any]:
        """
        Sort array using heap sort algorithm.
        
        Args:
            arr: Array to sort
        
        Returns:
            Sorted array
        """
        if len(arr) <= 1:
            return arr.copy()
        
        # Build max heap
        max_heap = MaxHeap(arr)
        
        # Extract elements one by one
        sorted_arr = []
        while not max_heap.is_empty():
            sorted_arr.append(max_heap.extract_max())
        
        # Reverse to get ascending order
        return sorted_arr[::-1]

class PriorityQueue:
    """Priority Queue implementation using min heap."""
    
    def __init__(self):
        self.heap = MinHeap()
        self.entry_count = 0  # For stable ordering
    
    def enqueue(self, item: Any, priority: float) -> None:
        """
        Add item with priority to the queue.
        
        Args:
            item: Item to add
            priority: Priority value (lower = higher priority)
        """
        # Use tuple (priority, entry_count, item) for comparison
        entry = (priority, self.entry_count, item)
        self.heap.insert(entry)
        self.entry_count += 1
    
    def dequeue(self) -> Optional[Any]:
        """
        Remove and return highest priority item.
        
        Returns:
            Highest priority item or None if empty
        """
        if self.is_empty():
            return None
        
        priority, _, item = self.heap.extract_min()
        return item
    
    def peek(self) -> Optional[Any]:
        """
        Peek at highest priority item.
        
        Returns:
            Highest priority item or None if empty
        """
        if self.is_empty():
            return None
        
        priority, _, item = self.heap.peek_min()
        return item
    
    def is_empty(self) -> bool:
        """Check if queue is empty."""
        return self.heap.is_empty()
    
    def size(self) -> int:
        """Get size of the queue."""
        return len(self.heap)
    
    def __len__(self) -> int:
        """Return size of the queue."""
        return len(self.heap)

def heap_visualization(heap: List[Any], size: int) -> str:
    """
    Create a simple text visualization of the heap.
    
    Args:
        heap: Heap array
        size: Size of the heap
    
    Returns:
        String representation of the heap tree
    """
    if size == 0:
        return "Empty heap"
    
    def build_tree(index: int, level: int = 0, prefix: str = "Root: ") -> str:
        if index >= size:
            return ""
        
        result = "  " * level + prefix + str(heap[index]) + "\n"
        
        left_child = 2 * index + 1
        right_child = 2 * index + 2
        
        if left_child < size or right_child < size:
            if left_child < size:
                result += build_tree(left_child, level + 1, "L--- ")
            else:
                result += "  " * (level + 1) + "L--- None\n"
            
            if right_child < size:
                result += build_tree(right_child, level + 1, "R--- ")
            else:
                result += "  " * (level + 1) + "R--- None\n"
        
        return result
    
    return build_tree(0)

if __name__ == "__main__":
    print("HEAP DEMONSTRATION")
    print("=" * 50)
    
    # Min Heap Demo
    print("\n1. MIN HEAP")
    print("-" * 15)
    
    min_heap = MinHeap()
    
    # Insert elements
    elements = [20, 15, 30, 10, 5, 25, 40]
    print(f"Inserting elements: {elements}")
    
    for elem in elements:
        min_heap.insert(elem)
        print(f"Inserted {elem}: {min_heap}")
    
    print(f"\nHeap size: {len(min_heap)}")
    print(f"Minimum element: {min_heap.peek_min()}")
    
    print("\nHeap structure:")
    print(heap_visualization(min_heap.heap, min_heap.size))
    
    # Extract elements
    print("Extracting elements:")
    while not min_heap.is_empty():
        min_val = min_heap.extract_min()
        print(f"Extracted: {min_val}, Remaining: {min_heap}")
    
    # Max Heap Demo
    print("\n2. MAX HEAP")
    print("-" * 15)
    
    max_heap = MaxHeap([3, 9, 2, 1, 4, 5])
    print(f"Built from array [3, 9, 2, 1, 4, 5]: {max_heap}")
    
    print("\nHeap structure:")
    print(heap_visualization(max_heap.heap, max_heap.size))
    
    # Insert more elements
    max_heap.insert(10)
    max_heap.insert(7)
    print(f"After inserting 10 and 7: {max_heap}")
    
    print(f"Maximum element: {max_heap.peek_max()}")
    
    # Extract elements
    print("\nExtracting top 3 elements:")
    for i in range(3):
        if not max_heap.is_empty():
            max_val = max_heap.extract_max()
            print(f"Extracted: {max_val}, Remaining: {max_heap}")
    
    # Heap Sort Demo
    print("\n3. HEAP SORT")
    print("-" * 15)
    
    unsorted_array = [64, 34, 25, 12, 22, 11, 90]
    print(f"Original array: {unsorted_array}")
    
    sorted_array = HeapSort.sort(unsorted_array)
    print(f"Sorted array:   {sorted_array}")
    
    # Priority Queue Demo
    print("\n4. PRIORITY QUEUE")
    print("-" * 20)
    
    pq = PriorityQueue()
    
    # Add tasks with priorities
    tasks = [
        ("Complete project", 1),
        ("Answer emails", 3),
        ("Urgent meeting", 0),
        ("Lunch break", 4),
        ("Code review", 2)
    ]
    
    print("Adding tasks with priorities:")
    for task, priority in tasks:
        pq.enqueue(task, priority)
        print(f"  Added: '{task}' (priority {priority})")
    
    print(f"\nQueue size: {len(pq)}")
    print(f"Next task: '{pq.peek()}'")
    
    print("\nProcessing tasks by priority:")
    while not pq.is_empty():
        task = pq.dequeue()
        print(f"  Processing: '{task}'")
    
    # Performance Comparison
    print("\n5. PERFORMANCE COMPARISON")
    print("-" * 30)
    
    import random
    
    # Test with different sizes
    sizes = [100, 1000, 5000]
    
    for size in sizes:
        print(f"\nTesting with {size} elements:")
        
        # Generate random data
        data = [random.randint(1, 10000) for _ in range(size)]
        
        # Min Heap operations
        start_time = time.time()
        min_heap_test = MinHeap()
        for item in data:
            min_heap_test.insert(item)
        
        # Extract all elements
        extracted = []
        while not min_heap_test.is_empty():
            extracted.append(min_heap_test.extract_min())
        
        min_heap_time = time.time() - start_time
        
        # Built-in heap operations (for comparison)
        import heapq
        start_time = time.time()
        heap_copy = data.copy()
        heapq.heapify(heap_copy)
        
        extracted_builtin = []
        while heap_copy:
            extracted_builtin.append(heapq.heappop(heap_copy))
        
        builtin_time = time.time() - start_time
        
        # Heap sort
        start_time = time.time()
        sorted_result = HeapSort.sort(data)
        heap_sort_time = time.time() - start_time
        
        print(f"  Custom Min Heap: {min_heap_time:.4f} seconds")
        print(f"  Built-in heapq:  {builtin_time:.4f} seconds")
        print(f"  Heap Sort:       {heap_sort_time:.4f} seconds")
        
        # Verify results are the same
        assert extracted == extracted_builtin == sorted_result
        print("  ✓ All results match")
    
    print("\nHeap operations completed successfully!")
