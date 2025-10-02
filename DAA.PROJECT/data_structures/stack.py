"""
Stack Implementation
LIFO (Last In, First Out) data structure with various implementations.
"""

from typing import Any, Optional, List, Generic, TypeVar
import time
from collections import deque

T = TypeVar('T')

class ArrayStack(Generic[T]):
    """
    Stack implementation using Python list (dynamic array).
    
    Operations:
    - Push: O(1) amortized
    - Pop: O(1)
    - Peek: O(1)
    - Size: O(1)
    """
    
    def __init__(self, capacity: Optional[int] = None):
        self._items: List[T] = []
        self._capacity = capacity
    
    def push(self, item: T) -> bool:
        """
        Push an item onto the stack.
        
        Args:
            item: Item to push
        
        Returns:
            True if successful, False if stack is full
        """
        if self._capacity is not None and len(self._items) >= self._capacity:
            return False
        
        self._items.append(item)
        return True
    
    def pop(self) -> Optional[T]:
        """
        Pop an item from the stack.
        
        Returns:
            Top item or None if stack is empty
        """
        if self.is_empty():
            return None
        
        return self._items.pop()
    
    def peek(self) -> Optional[T]:
        """
        Peek at the top item without removing it.
        
        Returns:
            Top item or None if stack is empty
        """
        if self.is_empty():
            return None
        
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """Check if stack is empty."""
        return len(self._items) == 0
    
    def is_full(self) -> bool:
        """Check if stack is full."""
        return self._capacity is not None and len(self._items) >= self._capacity
    
    def size(self) -> int:
        """Get the size of the stack."""
        return len(self._items)
    
    def clear(self) -> None:
        """Clear all items from the stack."""
        self._items.clear()
    
    def to_list(self) -> List[T]:
        """Convert stack to list (bottom to top)."""
        return self._items.copy()
    
    def __str__(self) -> str:
        """String representation of the stack."""
        if self.is_empty():
            return "Stack: []"
        
        return f"Stack: [{''.join(str(item) + ' ' for item in self._items)}] <- top"
    
    def __len__(self) -> int:
        """Return the size of the stack."""
        return len(self._items)

class ListNode:
    """Node for linked list implementation."""
    
    def __init__(self, data: T):
        self.data = data
        self.next: Optional['ListNode'] = None

class LinkedStack(Generic[T]):
    """
    Stack implementation using linked list.
    
    Operations:
    - Push: O(1)
    - Pop: O(1)
    - Peek: O(1)
    - Size: O(1)
    """
    
    def __init__(self):
        self._top: Optional[ListNode] = None
        self._size = 0
    
    def push(self, item: T) -> bool:
        """
        Push an item onto the stack.
        
        Args:
            item: Item to push
        
        Returns:
            Always True (no capacity limit)
        """
        new_node = ListNode(item)
        new_node.next = self._top
        self._top = new_node
        self._size += 1
        return True
    
    def pop(self) -> Optional[T]:
        """
        Pop an item from the stack.
        
        Returns:
            Top item or None if stack is empty
        """
        if self.is_empty():
            return None
        
        data = self._top.data
        self._top = self._top.next
        self._size -= 1
        return data
    
    def peek(self) -> Optional[T]:
        """
        Peek at the top item without removing it.
        
        Returns:
            Top item or None if stack is empty
        """
        if self.is_empty():
            return None
        
        return self._top.data
    
    def is_empty(self) -> bool:
        """Check if stack is empty."""
        return self._top is None
    
    def size(self) -> int:
        """Get the size of the stack."""
        return self._size
    
    def clear(self) -> None:
        """Clear all items from the stack."""
        self._top = None
        self._size = 0
    
    def to_list(self) -> List[T]:
        """Convert stack to list (bottom to top)."""
        items = []
        current = self._top
        
        # Collect items from top to bottom
        while current:
            items.append(current.data)
            current = current.next
        
        # Reverse to get bottom to top order
        return items[::-1]
    
    def __str__(self) -> str:
        """String representation of the stack."""
        if self.is_empty():
            return "Stack: []"
        
        items = []
        current = self._top
        while current:
            items.append(str(current.data))
            current = current.next
        
        return f"Stack: [{' '.join(items[::-1])}] <- top"
    
    def __len__(self) -> int:
        """Return the size of the stack."""
        return self._size

class DequeStack(Generic[T]):
    """
    Stack implementation using collections.deque.
    Optimized for performance.
    
    Operations:
    - Push: O(1)
    - Pop: O(1)
    - Peek: O(1)
    - Size: O(1)
    """
    
    def __init__(self):
        self._items: deque = deque()
    
    def push(self, item: T) -> bool:
        """
        Push an item onto the stack.
        
        Args:
            item: Item to push
        
        Returns:
            Always True
        """
        self._items.append(item)
        return True
    
    def pop(self) -> Optional[T]:
        """
        Pop an item from the stack.
        
        Returns:
            Top item or None if stack is empty
        """
        if self.is_empty():
            return None
        
        return self._items.pop()
    
    def peek(self) -> Optional[T]:
        """
        Peek at the top item without removing it.
        
        Returns:
            Top item or None if stack is empty
        """
        if self.is_empty():
            return None
        
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """Check if stack is empty."""
        return len(self._items) == 0
    
    def size(self) -> int:
        """Get the size of the stack."""
        return len(self._items)
    
    def clear(self) -> None:
        """Clear all items from the stack."""
        self._items.clear()
    
    def to_list(self) -> List[T]:
        """Convert stack to list (bottom to top)."""
        return list(self._items)
    
    def __str__(self) -> str:
        """String representation of the stack."""
        if self.is_empty():
            return "Stack: []"
        
        return f"Stack: [{' '.join(str(item) for item in self._items)}] <- top"
    
    def __len__(self) -> int:
        """Return the size of the stack."""
        return len(self._items)

class StackApplications:
    """Common stack applications and algorithms."""
    
    @staticmethod
    def is_balanced_parentheses(expression: str) -> bool:
        """
        Check if parentheses in expression are balanced.
        
        Args:
            expression: String with parentheses to check
        
        Returns:
            True if balanced, False otherwise
        """
        stack = ArrayStack()
        opening = {'(', '[', '{'}
        closing = {')', ']', '}'}
        pairs = {'(': ')', '[': ']', '{': '}'}
        
        for char in expression:
            if char in opening:
                stack.push(char)
            elif char in closing:
                if stack.is_empty():
                    return False
                
                top = stack.pop()
                if pairs[top] != char:
                    return False
        
        return stack.is_empty()
    
    @staticmethod
    def evaluate_postfix(expression: str) -> float:
        """
        Evaluate postfix expression.
        
        Args:
            expression: Postfix expression (space-separated)
        
        Returns:
            Result of evaluation
        """
        stack = ArrayStack()
        tokens = expression.split()
        
        operators = {'+', '-', '*', '/', '^'}
        
        for token in tokens:
            if token in operators:
                if stack.size() < 2:
                    raise ValueError("Invalid postfix expression")
                
                operand2 = stack.pop()
                operand1 = stack.pop()
                
                if token == '+':
                    result = operand1 + operand2
                elif token == '-':
                    result = operand1 - operand2
                elif token == '*':
                    result = operand1 * operand2
                elif token == '/':
                    if operand2 == 0:
                        raise ValueError("Division by zero")
                    result = operand1 / operand2
                elif token == '^':
                    result = operand1 ** operand2
                
                stack.push(result)
            else:
                try:
                    stack.push(float(token))
                except ValueError:
                    raise ValueError(f"Invalid token: {token}")
        
        if stack.size() != 1:
            raise ValueError("Invalid postfix expression")
        
        return stack.pop()
    
    @staticmethod
    def infix_to_postfix(expression: str) -> str:
        """
        Convert infix expression to postfix.
        
        Args:
            expression: Infix expression
        
        Returns:
            Postfix expression
        """
        stack = ArrayStack()
        output = []
        
        precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
        right_associative = {'^'}
        
        tokens = expression.replace('(', ' ( ').replace(')', ' ) ').split()
        
        for token in tokens:
            if token.isdigit() or token.replace('.', '').isdigit():
                output.append(token)
            elif token == '(':
                stack.push(token)
            elif token == ')':
                while not stack.is_empty() and stack.peek() != '(':
                    output.append(stack.pop())
                stack.pop()  # Remove '('
            elif token in precedence:
                while (not stack.is_empty() and 
                       stack.peek() in precedence and
                       (precedence[stack.peek()] > precedence[token] or
                        (precedence[stack.peek()] == precedence[token] and 
                         token not in right_associative))):
                    output.append(stack.pop())
                stack.push(token)
        
        while not stack.is_empty():
            output.append(stack.pop())
        
        return ' '.join(output)
    
    @staticmethod
    def reverse_string(s: str) -> str:
        """
        Reverse a string using stack.
        
        Args:
            s: String to reverse
        
        Returns:
            Reversed string
        """
        stack = ArrayStack()
        
        for char in s:
            stack.push(char)
        
        reversed_str = ""
        while not stack.is_empty():
            reversed_str += stack.pop()
        
        return reversed_str
    
    @staticmethod
    def next_greater_element(arr: List[int]) -> List[Optional[int]]:
        """
        Find next greater element for each element in array.
        
        Args:
            arr: Input array
        
        Returns:
            Array with next greater elements (None if not found)
        """
        stack = ArrayStack()
        result = [None] * len(arr)
        
        for i in range(len(arr) - 1, -1, -1):
            # Pop elements smaller than current
            while not stack.is_empty() and stack.peek() <= arr[i]:
                stack.pop()
            
            # If stack is not empty, top is the next greater element
            if not stack.is_empty():
                result[i] = stack.peek()
            
            # Push current element
            stack.push(arr[i])
        
        return result

def analyze_performance():
    """Analyze performance of different stack implementations."""
    import matplotlib.pyplot as plt
    import random
    
    sizes = [1000, 5000, 10000, 20000, 50000]
    
    implementations = {
        'Array Stack': ArrayStack,
        'Linked Stack': LinkedStack,
        'Deque Stack': DequeStack
    }
    
    operations = ['Push', 'Pop', 'Peek']
    results = {impl: {op: [] for op in operations} for impl in implementations}
    
    print("Stack Performance Analysis")
    print("=" * 50)
    
    for size in sizes:
        print(f"\nTesting with {size} operations:")
        
        for impl_name, impl_class in implementations.items():
            stack = impl_class()
            
            # Test Push
            start_time = time.time()
            for i in range(size):
                stack.push(random.randint(1, 1000))
            push_time = time.time() - start_time
            results[impl_name]['Push'].append(push_time)
            
            # Test Peek
            start_time = time.time()
            for _ in range(min(1000, size)):  # Limit peek operations
                stack.peek()
            peek_time = time.time() - start_time
            results[impl_name]['Peek'].append(peek_time)
            
            # Test Pop
            start_time = time.time()
            for _ in range(size):
                if not stack.is_empty():
                    stack.pop()
            pop_time = time.time() - start_time
            results[impl_name]['Pop'].append(pop_time)
            
            print(f"{impl_name:15} | Push: {push_time:.4f}s | Pop: {pop_time:.4f}s | Peek: {peek_time:.6f}s")
    
    # Plot results
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    for i, operation in enumerate(operations):
        for impl_name in implementations:
            axes[i].plot(sizes, results[impl_name][operation], 'o-', label=impl_name)
        
        axes[i].set_title(f'{operation} Performance')
        axes[i].set_xlabel('Number of Operations')
        axes[i].set_ylabel('Time (seconds)')
        axes[i].legend()
        axes[i].grid(True)
    
    plt.tight_layout()
    plt.savefig('stack_performance.png')
    plt.show()

if __name__ == "__main__":
    print("STACK DEMONSTRATION")
    print("=" * 50)
    
    # Array Stack Demo
    print("\n1. ARRAY STACK")
    print("-" * 20)
    
    stack = ArrayStack()
    
    # Push operations
    print("Pushing elements: 1, 2, 3, 4, 5")
    for i in range(1, 6):
        stack.push(i)
    
    print(f"Stack: {stack}")
    print(f"Size: {stack.size()}")
    print(f"Top element (peek): {stack.peek()}")
    
    # Pop operations
    print(f"Pop: {stack.pop()}")
    print(f"Pop: {stack.pop()}")
    print(f"Stack after pops: {stack}")
    
    # Linked Stack Demo
    print("\n2. LINKED STACK")
    print("-" * 20)
    
    linked_stack = LinkedStack()
    
    print("Pushing elements: A, B, C, D")
    for char in ['A', 'B', 'C', 'D']:
        linked_stack.push(char)
    
    print(f"Stack: {linked_stack}")
    print(f"Size: {linked_stack.size()}")
    
    # Stack Applications Demo
    print("\n3. STACK APPLICATIONS")
    print("-" * 25)
    
    apps = StackApplications()
    
    # Balanced parentheses
    test_expressions = [
        "((()))",
        "([{}])",
        "((())",
        "([)]",
        "{[()()]}"
    ]
    
    print("Balanced Parentheses Check:")
    for expr in test_expressions:
        result = apps.is_balanced_parentheses(expr)
        print(f"'{expr}': {'Balanced' if result else 'Not Balanced'}")
    
    # Postfix evaluation
    print("\nPostfix Expression Evaluation:")
    postfix_expressions = [
        "3 4 + 2 *",      # (3 + 4) * 2 = 14
        "15 7 1 1 + - / 3 * 2 1 1 + + -",  # Complex expression
        "5 1 2 + 4 * + 3 -"  # 5 + ((1 + 2) * 4) - 3 = 14
    ]
    
    for expr in postfix_expressions:
        try:
            result = apps.evaluate_postfix(expr)
            print(f"'{expr}' = {result}")
        except Exception as e:
            print(f"'{expr}': Error - {e}")
    
    # Infix to postfix conversion
    print("\nInfix to Postfix Conversion:")
    infix_expressions = [
        "3 + 4 * 2",
        "( 3 + 4 ) * 2",
        "A + B * C + D",
        "( A + B ) * ( C + D )"
    ]
    
    for expr in infix_expressions:
        postfix = apps.infix_to_postfix(expr)
        print(f"'{expr}' -> '{postfix}'")
    
    # String reversal
    print("\nString Reversal:")
    test_strings = ["hello", "world", "stack"]
    for s in test_strings:
        reversed_s = apps.reverse_string(s)
        print(f"'{s}' -> '{reversed_s}'")
    
    # Next greater element
    print("\nNext Greater Element:")
    test_arrays = [
        [4, 5, 2, 25],
        [13, 7, 6, 12],
        [1, 2, 3, 4, 5]
    ]
    
    for arr in test_arrays:
        nge = apps.next_greater_element(arr)
        print(f"{arr} -> {nge}")
    
    # Performance comparison
    print("\n4. PERFORMANCE COMPARISON")
    print("-" * 30)
    
    # Quick performance test
    n = 10000
    implementations = {
        'Array': ArrayStack(),
        'Linked': LinkedStack(),
        'Deque': DequeStack()
    }
    
    for name, stack_impl in implementations.items():
        start_time = time.time()
        
        # Push n elements
        for i in range(n):
            stack_impl.push(i)
        
        # Pop all elements
        while not stack_impl.is_empty():
            stack_impl.pop()
        
        end_time = time.time()
        print(f"{name} Stack: {end_time - start_time:.4f} seconds for {n} push+pop operations")
    
    print("\nStack operations completed successfully!")
    # analyze_performance()  # Uncomment to run detailed performance analysis
