"""
Linked List Implementation
Various types of linked lists with comprehensive operations.
"""

from typing import Any, Optional, List, Iterator
import time

class ListNode:
    """Node for singly linked list."""
    
    def __init__(self, data: Any):
        self.data = data
        self.next: Optional['ListNode'] = None
    
    def __str__(self):
        return str(self.data)

class SinglyLinkedList:
    """
    Singly Linked List implementation.
    
    Operations:
    - Insert: O(1) at head, O(n) at tail/position
    - Delete: O(1) at head, O(n) at tail/position
    - Search: O(n)
    - Access: O(n)
    """
    
    def __init__(self):
        self.head: Optional[ListNode] = None
        self.size = 0
    
    def is_empty(self) -> bool:
        """Check if list is empty."""
        return self.head is None
    
    def get_size(self) -> int:
        """Get the size of the list."""
        return self.size
    
    def insert_at_head(self, data: Any) -> None:
        """
        Insert element at the head of the list.
        Time Complexity: O(1)
        """
        new_node = ListNode(data)
        new_node.next = self.head
        self.head = new_node
        self.size += 1
    
    def insert_at_tail(self, data: Any) -> None:
        """
        Insert element at the tail of the list.
        Time Complexity: O(n)
        """
        new_node = ListNode(data)
        
        if self.is_empty():
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        
        self.size += 1
    
    def insert_at_position(self, data: Any, position: int) -> bool:
        """
        Insert element at specific position.
        Time Complexity: O(n)
        
        Args:
            data: Data to insert
            position: Position to insert at (0-indexed)
        
        Returns:
            True if insertion successful, False otherwise
        """
        if position < 0 or position > self.size:
            return False
        
        if position == 0:
            self.insert_at_head(data)
            return True
        
        new_node = ListNode(data)
        current = self.head
        
        for _ in range(position - 1):
            current = current.next
        
        new_node.next = current.next
        current.next = new_node
        self.size += 1
        return True
    
    def delete_at_head(self) -> Optional[Any]:
        """
        Delete element at the head of the list.
        Time Complexity: O(1)
        
        Returns:
            Data of deleted node or None if empty
        """
        if self.is_empty():
            return None
        
        data = self.head.data
        self.head = self.head.next
        self.size -= 1
        return data
    
    def delete_at_tail(self) -> Optional[Any]:
        """
        Delete element at the tail of the list.
        Time Complexity: O(n)
        
        Returns:
            Data of deleted node or None if empty
        """
        if self.is_empty():
            return None
        
        if self.head.next is None:  # Only one element
            return self.delete_at_head()
        
        current = self.head
        while current.next.next:
            current = current.next
        
        data = current.next.data
        current.next = None
        self.size -= 1
        return data
    
    def delete_by_value(self, value: Any) -> bool:
        """
        Delete first occurrence of value.
        Time Complexity: O(n)
        
        Args:
            value: Value to delete
        
        Returns:
            True if deletion successful, False if value not found
        """
        if self.is_empty():
            return False
        
        if self.head.data == value:
            self.delete_at_head()
            return True
        
        current = self.head
        while current.next and current.next.data != value:
            current = current.next
        
        if current.next:
            current.next = current.next.next
            self.size -= 1
            return True
        
        return False
    
    def search(self, value: Any) -> int:
        """
        Search for value and return its position.
        Time Complexity: O(n)
        
        Args:
            value: Value to search for
        
        Returns:
            Position of value (0-indexed) or -1 if not found
        """
        current = self.head
        position = 0
        
        while current:
            if current.data == value:
                return position
            current = current.next
            position += 1
        
        return -1
    
    def get_at_position(self, position: int) -> Optional[Any]:
        """
        Get element at specific position.
        Time Complexity: O(n)
        
        Args:
            position: Position to get (0-indexed)
        
        Returns:
            Data at position or None if invalid position
        """
        if position < 0 or position >= self.size:
            return None
        
        current = self.head
        for _ in range(position):
            current = current.next
        
        return current.data
    
    def reverse(self) -> None:
        """
        Reverse the linked list.
        Time Complexity: O(n)
        """
        prev = None
        current = self.head
        
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        
        self.head = prev
    
    def to_list(self) -> List[Any]:
        """Convert linked list to Python list."""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result
    
    def __str__(self) -> str:
        """String representation of the list."""
        if self.is_empty():
            return "[]"
        
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        
        return " -> ".join(elements) + " -> None"
    
    def __iter__(self) -> Iterator[Any]:
        """Make the list iterable."""
        current = self.head
        while current:
            yield current.data
            current = current.next
    
    def __len__(self) -> int:
        """Return length of the list."""
        return self.size

class DoublyListNode:
    """Node for doubly linked list."""
    
    def __init__(self, data: Any):
        self.data = data
        self.next: Optional['DoublyListNode'] = None
        self.prev: Optional['DoublyListNode'] = None
    
    def __str__(self):
        return str(self.data)

class DoublyLinkedList:
    """
    Doubly Linked List implementation.
    
    Operations:
    - Insert: O(1) at head/tail, O(n) at position
    - Delete: O(1) at head/tail, O(n) at position
    - Search: O(n)
    - Access: O(n)
    """
    
    def __init__(self):
        self.head: Optional[DoublyListNode] = None
        self.tail: Optional[DoublyListNode] = None
        self.size = 0
    
    def is_empty(self) -> bool:
        """Check if list is empty."""
        return self.head is None
    
    def get_size(self) -> int:
        """Get the size of the list."""
        return self.size
    
    def insert_at_head(self, data: Any) -> None:
        """
        Insert element at the head of the list.
        Time Complexity: O(1)
        """
        new_node = DoublyListNode(data)
        
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        
        self.size += 1
    
    def insert_at_tail(self, data: Any) -> None:
        """
        Insert element at the tail of the list.
        Time Complexity: O(1)
        """
        new_node = DoublyListNode(data)
        
        if self.is_empty():
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        
        self.size += 1
    
    def delete_at_head(self) -> Optional[Any]:
        """
        Delete element at the head of the list.
        Time Complexity: O(1)
        """
        if self.is_empty():
            return None
        
        data = self.head.data
        
        if self.size == 1:
            self.head = self.tail = None
        else:
            self.head = self.head.next
            self.head.prev = None
        
        self.size -= 1
        return data
    
    def delete_at_tail(self) -> Optional[Any]:
        """
        Delete element at the tail of the list.
        Time Complexity: O(1)
        """
        if self.is_empty():
            return None
        
        data = self.tail.data
        
        if self.size == 1:
            self.head = self.tail = None
        else:
            self.tail = self.tail.prev
            self.tail.next = None
        
        self.size -= 1
        return data
    
    def search(self, value: Any) -> int:
        """
        Search for value and return its position.
        Time Complexity: O(n)
        """
        current = self.head
        position = 0
        
        while current:
            if current.data == value:
                return position
            current = current.next
            position += 1
        
        return -1
    
    def reverse(self) -> None:
        """
        Reverse the doubly linked list.
        Time Complexity: O(n)
        """
        current = self.head
        
        while current:
            # Swap next and prev pointers
            current.next, current.prev = current.prev, current.next
            current = current.prev  # Move to next node (which is now prev)
        
        # Swap head and tail
        self.head, self.tail = self.tail, self.head
    
    def to_list(self) -> List[Any]:
        """Convert doubly linked list to Python list."""
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result
    
    def to_list_reverse(self) -> List[Any]:
        """Convert doubly linked list to Python list (reverse order)."""
        result = []
        current = self.tail
        while current:
            result.append(current.data)
            current = current.prev
        return result
    
    def __str__(self) -> str:
        """String representation of the list."""
        if self.is_empty():
            return "[]"
        
        elements = []
        current = self.head
        while current:
            elements.append(str(current.data))
            current = current.next
        
        return "None <- " + " <-> ".join(elements) + " -> None"
    
    def __iter__(self) -> Iterator[Any]:
        """Make the list iterable."""
        current = self.head
        while current:
            yield current.data
            current = current.next
    
    def __len__(self) -> int:
        """Return length of the list."""
        return self.size

class CircularLinkedList:
    """
    Circular Linked List implementation.
    Last node points back to the first node.
    """
    
    def __init__(self):
        self.head: Optional[ListNode] = None
        self.size = 0
    
    def is_empty(self) -> bool:
        """Check if list is empty."""
        return self.head is None
    
    def get_size(self) -> int:
        """Get the size of the list."""
        return self.size
    
    def insert_at_head(self, data: Any) -> None:
        """
        Insert element at the head of the list.
        Time Complexity: O(n) - need to update last node's pointer
        """
        new_node = ListNode(data)
        
        if self.is_empty():
            self.head = new_node
            new_node.next = new_node  # Point to itself
        else:
            # Find the last node
            current = self.head
            while current.next != self.head:
                current = current.next
            
            new_node.next = self.head
            current.next = new_node
            self.head = new_node
        
        self.size += 1
    
    def insert_at_tail(self, data: Any) -> None:
        """
        Insert element at the tail of the list.
        Time Complexity: O(n)
        """
        new_node = ListNode(data)
        
        if self.is_empty():
            self.head = new_node
            new_node.next = new_node
        else:
            # Find the last node
            current = self.head
            while current.next != self.head:
                current = current.next
            
            new_node.next = self.head
            current.next = new_node
        
        self.size += 1
    
    def delete_at_head(self) -> Optional[Any]:
        """
        Delete element at the head of the list.
        Time Complexity: O(n)
        """
        if self.is_empty():
            return None
        
        data = self.head.data
        
        if self.size == 1:
            self.head = None
        else:
            # Find the last node
            current = self.head
            while current.next != self.head:
                current = current.next
            
            current.next = self.head.next
            self.head = self.head.next
        
        self.size -= 1
        return data
    
    def search(self, value: Any) -> int:
        """
        Search for value and return its position.
        Time Complexity: O(n)
        """
        if self.is_empty():
            return -1
        
        current = self.head
        position = 0
        
        while True:
            if current.data == value:
                return position
            current = current.next
            position += 1
            
            if current == self.head:  # Completed full circle
                break
        
        return -1
    
    def to_list(self) -> List[Any]:
        """Convert circular linked list to Python list."""
        if self.is_empty():
            return []
        
        result = []
        current = self.head
        
        while True:
            result.append(current.data)
            current = current.next
            if current == self.head:
                break
        
        return result
    
    def __str__(self) -> str:
        """String representation of the list."""
        if self.is_empty():
            return "[]"
        
        elements = []
        current = self.head
        
        while True:
            elements.append(str(current.data))
            current = current.next
            if current == self.head:
                break
        
        return " -> ".join(elements) + " -> (back to head)"
    
    def __iter__(self) -> Iterator[Any]:
        """Make the list iterable."""
        if self.is_empty():
            return
        
        current = self.head
        while True:
            yield current.data
            current = current.next
            if current == self.head:
                break
    
    def __len__(self) -> int:
        """Return length of the list."""
        return self.size

def analyze_performance():
    """Analyze performance of different linked list operations."""
    import matplotlib.pyplot as plt
    import random
    
    sizes = [100, 500, 1000, 2000, 5000]
    
    # Test different operations
    operations = {
        'Insert at Head': lambda ll, data: ll.insert_at_head(data),
        'Insert at Tail': lambda ll, data: ll.insert_at_tail(data),
        'Delete at Head': lambda ll, _: ll.delete_at_head(),
        'Search': lambda ll, data: ll.search(data)
    }
    
    results = {
        'Singly': {op: [] for op in operations},
        'Doubly': {op: [] for op in operations},
        'Circular': {op: [] for op in operations}
    }
    
    print("Linked List Performance Analysis")
    print("=" * 50)
    
    for size in sizes:
        print(f"\nTesting with size: {size}")
        
        # Create lists
        singly_ll = SinglyLinkedList()
        doubly_ll = DoublyLinkedList()
        circular_ll = CircularLinkedList()
        
        lists = {'Singly': singly_ll, 'Doubly': doubly_ll, 'Circular': circular_ll}
        
        # Pre-populate lists
        for i in range(size):
            for ll in lists.values():
                ll.insert_at_tail(random.randint(1, 1000))
        
        for op_name, op_func in operations.items():
            for list_type, ll in lists.items():
                start_time = time.time()
                
                if op_name == 'Search':
                    # Search for a random element
                    target = random.choice(ll.to_list())
                    op_func(ll, target)
                else:
                    op_func(ll, random.randint(1, 1000))
                
                end_time = time.time()
                results[list_type][op_name].append(end_time - start_time)
                
                print(f"{list_type} {op_name}: {end_time - start_time:.6f}s")
    
    # Plot results
    fig, axes = plt.subplots(2, 2, figsize=(15, 10))
    axes = axes.flatten()
    
    for i, (op_name, _) in enumerate(operations.items()):
        for list_type in results:
            axes[i].plot(sizes, results[list_type][op_name], 'o-', label=list_type)
        
        axes[i].set_title(f'{op_name} Performance')
        axes[i].set_xlabel('List Size')
        axes[i].set_ylabel('Time (seconds)')
        axes[i].legend()
        axes[i].grid(True)
    
    plt.tight_layout()
    plt.savefig('linked_list_performance.png')
    plt.show()

if __name__ == "__main__":
    print("LINKED LIST DEMONSTRATION")
    print("=" * 50)
    
    # Singly Linked List Demo
    print("\n1. SINGLY LINKED LIST")
    print("-" * 30)
    
    sll = SinglyLinkedList()
    
    # Insert operations
    print("Inserting elements...")
    sll.insert_at_head(1)
    sll.insert_at_head(2)
    sll.insert_at_tail(3)
    sll.insert_at_tail(4)
    sll.insert_at_position(5, 2)
    
    print(f"List: {sll}")
    print(f"Size: {len(sll)}")
    
    # Search operations
    print(f"Search for 3: position {sll.search(3)}")
    print(f"Element at position 2: {sll.get_at_position(2)}")
    
    # Delete operations
    print(f"Delete at head: {sll.delete_at_head()}")
    print(f"Delete at tail: {sll.delete_at_tail()}")
    print(f"List after deletions: {sll}")
    
    # Reverse
    sll.reverse()
    print(f"Reversed list: {sll}")
    
    # Doubly Linked List Demo
    print("\n2. DOUBLY LINKED LIST")
    print("-" * 30)
    
    dll = DoublyLinkedList()
    
    # Insert operations
    print("Inserting elements...")
    dll.insert_at_head(10)
    dll.insert_at_head(20)
    dll.insert_at_tail(30)
    dll.insert_at_tail(40)
    
    print(f"List: {dll}")
    print(f"Forward: {dll.to_list()}")
    print(f"Backward: {dll.to_list_reverse()}")
    
    # Delete operations
    print(f"Delete at head: {dll.delete_at_head()}")
    print(f"Delete at tail: {dll.delete_at_tail()}")
    print(f"List after deletions: {dll}")
    
    # Circular Linked List Demo
    print("\n3. CIRCULAR LINKED LIST")
    print("-" * 30)
    
    cll = CircularLinkedList()
    
    # Insert operations
    print("Inserting elements...")
    cll.insert_at_head(100)
    cll.insert_at_head(200)
    cll.insert_at_tail(300)
    cll.insert_at_tail(400)
    
    print(f"List: {cll}")
    print(f"As Python list: {cll.to_list()}")
    
    # Delete operations
    print(f"Delete at head: {cll.delete_at_head()}")
    print(f"List after deletion: {cll}")
    
    # Iteration demo
    print("\nIteration through lists:")
    print("Singly:", [x for x in sll])
    print("Doubly:", [x for x in dll])
    print("Circular:", [x for x in cll])
    
    # Performance analysis
    print("\nRunning performance analysis...")
    # analyze_performance()  # Uncomment to run performance analysis
