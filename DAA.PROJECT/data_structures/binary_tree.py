"""
Binary Tree Implementation
Various tree operations and traversals.
"""

from typing import Any, Optional, List, Callable
from collections import deque
import time

class TreeNode:
    """Node for binary tree."""
    
    def __init__(self, data: Any):
        self.data = data
        self.left: Optional['TreeNode'] = None
        self.right: Optional['TreeNode'] = None
    
    def __str__(self):
        return str(self.data)

class BinaryTree:
    """
    Binary Tree implementation with various operations.
    
    Operations:
    - Insert: O(n) worst case (unbalanced)
    - Search: O(n) worst case
    - Delete: O(n) worst case
    - Traversals: O(n)
    """
    
    def __init__(self):
        self.root: Optional[TreeNode] = None
        self.size = 0
    
    def insert(self, data: Any) -> bool:
        """
        Insert a node in the binary tree (level order insertion).
        
        Args:
            data: Data to insert
        
        Returns:
            True if insertion successful
        """
        new_node = TreeNode(data)
        
        if not self.root:
            self.root = new_node
            self.size += 1
            return True
        
        # Level order insertion using queue
        queue = deque([self.root])
        
        while queue:
            node = queue.popleft()
            
            if not node.left:
                node.left = new_node
                self.size += 1
                return True
            elif not node.right:
                node.right = new_node
                self.size += 1
                return True
            else:
                queue.append(node.left)
                queue.append(node.right)
        
        return False
    
    def search(self, data: Any) -> bool:
        """
        Search for a value in the tree.
        
        Args:
            data: Data to search for
        
        Returns:
            True if found, False otherwise
        """
        return self._search_recursive(self.root, data)
    
    def _search_recursive(self, node: Optional[TreeNode], data: Any) -> bool:
        """Recursive helper for search."""
        if not node:
            return False
        
        if node.data == data:
            return True
        
        return (self._search_recursive(node.left, data) or 
                self._search_recursive(node.right, data))
    
    def delete(self, data: Any) -> bool:
        """
        Delete a node from the tree.
        
        Args:
            data: Data to delete
        
        Returns:
            True if deletion successful
        """
        if not self.root:
            return False
        
        # Find the node to delete and its parent
        target_node = None
        queue = deque([self.root])
        
        while queue:
            node = queue.popleft()
            
            if node.data == data:
                target_node = node
                break
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        if not target_node:
            return False
        
        # Find the deepest rightmost node
        queue = deque([self.root])
        deepest_node = None
        
        while queue:
            deepest_node = queue.popleft()
            
            if deepest_node.left:
                queue.append(deepest_node.left)
            if deepest_node.right:
                queue.append(deepest_node.right)
        
        # Replace target node's data with deepest node's data
        target_node.data = deepest_node.data
        
        # Delete the deepest node
        self._delete_deepest(deepest_node)
        self.size -= 1
        return True
    
    def _delete_deepest(self, target: TreeNode) -> None:
        """Delete the deepest rightmost node."""
        queue = deque([self.root])
        
        while queue:
            node = queue.popleft()
            
            if node == target:
                node = None
                return
            
            if node.right:
                if node.right == target:
                    node.right = None
                    return
                else:
                    queue.append(node.right)
            
            if node.left:
                if node.left == target:
                    node.left = None
                    return
                else:
                    queue.append(node.left)
    
    # Traversal Methods
    def inorder_traversal(self) -> List[Any]:
        """
        Inorder traversal: Left -> Root -> Right
        
        Returns:
            List of values in inorder
        """
        result = []
        self._inorder_recursive(self.root, result)
        return result
    
    def _inorder_recursive(self, node: Optional[TreeNode], result: List[Any]) -> None:
        """Recursive helper for inorder traversal."""
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.data)
            self._inorder_recursive(node.right, result)
    
    def preorder_traversal(self) -> List[Any]:
        """
        Preorder traversal: Root -> Left -> Right
        
        Returns:
            List of values in preorder
        """
        result = []
        self._preorder_recursive(self.root, result)
        return result
    
    def _preorder_recursive(self, node: Optional[TreeNode], result: List[Any]) -> None:
        """Recursive helper for preorder traversal."""
        if node:
            result.append(node.data)
            self._preorder_recursive(node.left, result)
            self._preorder_recursive(node.right, result)
    
    def postorder_traversal(self) -> List[Any]:
        """
        Postorder traversal: Left -> Right -> Root
        
        Returns:
            List of values in postorder
        """
        result = []
        self._postorder_recursive(self.root, result)
        return result
    
    def _postorder_recursive(self, node: Optional[TreeNode], result: List[Any]) -> None:
        """Recursive helper for postorder traversal."""
        if node:
            self._postorder_recursive(node.left, result)
            self._postorder_recursive(node.right, result)
            result.append(node.data)
    
    def level_order_traversal(self) -> List[Any]:
        """
        Level order traversal (BFS).
        
        Returns:
            List of values in level order
        """
        if not self.root:
            return []
        
        result = []
        queue = deque([self.root])
        
        while queue:
            node = queue.popleft()
            result.append(node.data)
            
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        
        return result
    
    def height(self) -> int:
        """
        Calculate height of the tree.
        
        Returns:
            Height of the tree (-1 for empty tree)
        """
        return self._height_recursive(self.root)
    
    def _height_recursive(self, node: Optional[TreeNode]) -> int:
        """Recursive helper for height calculation."""
        if not node:
            return -1
        
        left_height = self._height_recursive(node.left)
        right_height = self._height_recursive(node.right)
        
        return max(left_height, right_height) + 1
    
    def count_nodes(self) -> int:
        """
        Count total number of nodes.
        
        Returns:
            Number of nodes in the tree
        """
        return self.size
    
    def count_leaves(self) -> int:
        """
        Count leaf nodes.
        
        Returns:
            Number of leaf nodes
        """
        return self._count_leaves_recursive(self.root)
    
    def _count_leaves_recursive(self, node: Optional[TreeNode]) -> int:
        """Recursive helper for counting leaves."""
        if not node:
            return 0
        
        if not node.left and not node.right:
            return 1
        
        return (self._count_leaves_recursive(node.left) + 
                self._count_leaves_recursive(node.right))
    
    def is_empty(self) -> bool:
        """Check if tree is empty."""
        return self.root is None
    
    def clear(self) -> None:
        """Clear the tree."""
        self.root = None
        self.size = 0
    
    def __len__(self) -> int:
        """Return the size of the tree."""
        return self.size

class BinarySearchTree(BinaryTree):
    """
    Binary Search Tree implementation.
    
    Properties:
    - Left subtree contains nodes with values less than root
    - Right subtree contains nodes with values greater than root
    - Both subtrees are also BSTs
    
    Operations:
    - Insert: O(log n) average, O(n) worst case
    - Search: O(log n) average, O(n) worst case
    - Delete: O(log n) average, O(n) worst case
    """
    
    def insert(self, data: Any) -> bool:
        """
        Insert a node in the BST maintaining BST property.
        
        Args:
            data: Data to insert
        
        Returns:
            True if insertion successful
        """
        self.root = self._insert_recursive(self.root, data)
        return True
    
    def _insert_recursive(self, node: Optional[TreeNode], data: Any) -> TreeNode:
        """Recursive helper for BST insertion."""
        if not node:
            self.size += 1
            return TreeNode(data)
        
        if data < node.data:
            node.left = self._insert_recursive(node.left, data)
        elif data > node.data:
            node.right = self._insert_recursive(node.right, data)
        # If data equals node.data, don't insert (no duplicates)
        
        return node
    
    def search(self, data: Any) -> bool:
        """
        Search for a value in the BST.
        
        Args:
            data: Data to search for
        
        Returns:
            True if found, False otherwise
        """
        return self._search_bst_recursive(self.root, data)
    
    def _search_bst_recursive(self, node: Optional[TreeNode], data: Any) -> bool:
        """Recursive helper for BST search."""
        if not node:
            return False
        
        if data == node.data:
            return True
        elif data < node.data:
            return self._search_bst_recursive(node.left, data)
        else:
            return self._search_bst_recursive(node.right, data)
    
    def delete(self, data: Any) -> bool:
        """
        Delete a node from the BST.
        
        Args:
            data: Data to delete
        
        Returns:
            True if deletion successful
        """
        if not self.search(data):
            return False
        
        self.root = self._delete_bst_recursive(self.root, data)
        self.size -= 1
        return True
    
    def _delete_bst_recursive(self, node: Optional[TreeNode], data: Any) -> Optional[TreeNode]:
        """Recursive helper for BST deletion."""
        if not node:
            return node
        
        if data < node.data:
            node.left = self._delete_bst_recursive(node.left, data)
        elif data > node.data:
            node.right = self._delete_bst_recursive(node.right, data)
        else:
            # Node to be deleted found
            
            # Case 1: Node with only right child or no child
            if not node.left:
                return node.right
            
            # Case 2: Node with only left child
            elif not node.right:
                return node.left
            
            # Case 3: Node with two children
            # Find the inorder successor (smallest in right subtree)
            successor = self._find_min_node(node.right)
            
            # Copy the successor's data to this node
            node.data = successor.data
            
            # Delete the successor
            node.right = self._delete_bst_recursive(node.right, successor.data)
        
        return node
    
    def _find_min_node(self, node: TreeNode) -> TreeNode:
        """Find the node with minimum value."""
        while node.left:
            node = node.left
        return node
    
    def find_min(self) -> Optional[Any]:
        """Find minimum value in BST."""
        if not self.root:
            return None
        
        node = self.root
        while node.left:
            node = node.left
        return node.data
    
    def find_max(self) -> Optional[Any]:
        """Find maximum value in BST."""
        if not self.root:
            return None
        
        node = self.root
        while node.right:
            node = node.right
        return node.data
    
    def is_valid_bst(self) -> bool:
        """Check if the tree is a valid BST."""
        return self._is_valid_bst_recursive(self.root, float('-inf'), float('inf'))
    
    def _is_valid_bst_recursive(self, node: Optional[TreeNode], min_val: float, max_val: float) -> bool:
        """Recursive helper for BST validation."""
        if not node:
            return True
        
        if node.data <= min_val or node.data >= max_val:
            return False
        
        return (self._is_valid_bst_recursive(node.left, min_val, node.data) and
                self._is_valid_bst_recursive(node.right, node.data, max_val))

def tree_visualization(root: Optional[TreeNode], level: int = 0, prefix: str = "Root: ") -> str:
    """
    Create a simple text visualization of the tree.
    
    Args:
        root: Root node of the tree
        level: Current level (for indentation)
        prefix: Prefix for the current node
    
    Returns:
        String representation of the tree
    """
    if not root:
        return ""
    
    result = "  " * level + prefix + str(root.data) + "\n"
    
    if root.left or root.right:
        if root.left:
            result += tree_visualization(root.left, level + 1, "L--- ")
        else:
            result += "  " * (level + 1) + "L--- None\n"
        
        if root.right:
            result += tree_visualization(root.right, level + 1, "R--- ")
        else:
            result += "  " * (level + 1) + "R--- None\n"
    
    return result

if __name__ == "__main__":
    print("BINARY TREE DEMONSTRATION")
    print("=" * 50)
    
    # Binary Tree Demo
    print("\n1. BINARY TREE")
    print("-" * 20)
    
    bt = BinaryTree()
    
    # Insert elements
    elements = [1, 2, 3, 4, 5, 6, 7]
    print(f"Inserting elements: {elements}")
    
    for elem in elements:
        bt.insert(elem)
    
    print(f"Tree size: {len(bt)}")
    print(f"Tree height: {bt.height()}")
    print(f"Leaf count: {bt.count_leaves()}")
    
    # Traversals
    print("\nTraversals:")
    print(f"Inorder:    {bt.inorder_traversal()}")
    print(f"Preorder:   {bt.preorder_traversal()}")
    print(f"Postorder:  {bt.postorder_traversal()}")
    print(f"Level order: {bt.level_order_traversal()}")
    
    # Search
    print(f"\nSearch for 5: {bt.search(5)}")
    print(f"Search for 10: {bt.search(10)}")
    
    # Tree visualization
    print("\nTree structure:")
    print(tree_visualization(bt.root))
    
    # Binary Search Tree Demo
    print("\n2. BINARY SEARCH TREE")
    print("-" * 30)
    
    bst = BinarySearchTree()
    
    # Insert elements
    bst_elements = [50, 30, 70, 20, 40, 60, 80]
    print(f"Inserting elements: {bst_elements}")
    
    for elem in bst_elements:
        bst.insert(elem)
    
    print(f"BST size: {len(bst)}")
    print(f"Is valid BST: {bst.is_valid_bst()}")
    
    # Traversals (inorder gives sorted order for BST)
    print("\nTraversals:")
    print(f"Inorder (sorted): {bst.inorder_traversal()}")
    print(f"Preorder:         {bst.preorder_traversal()}")
    print(f"Level order:      {bst.level_order_traversal()}")
    
    # Min and Max
    print(f"\nMinimum value: {bst.find_min()}")
    print(f"Maximum value: {bst.find_max()}")
    
    # Search
    print(f"\nSearch for 40: {bst.search(40)}")
    print(f"Search for 90: {bst.search(90)}")
    
    # BST visualization
    print("\nBST structure:")
    print(tree_visualization(bst.root))
    
    # Delete operations
    print("Deleting 20 (leaf node)...")
    bst.delete(20)
    print(f"Inorder after deletion: {bst.inorder_traversal()}")
    
    print("Deleting 30 (node with two children)...")
    bst.delete(30)
    print(f"Inorder after deletion: {bst.inorder_traversal()}")
    
    print("\nFinal BST structure:")
    print(tree_visualization(bst.root))
    
    # Performance comparison
    print("\n3. PERFORMANCE COMPARISON")
    print("-" * 30)
    
    import random
    
    # Compare insertion times
    n = 1000
    random_data = [random.randint(1, 10000) for _ in range(n)]
    
    # Binary Tree insertion
    bt_test = BinaryTree()
    start_time = time.time()
    for data in random_data:
        bt_test.insert(data)
    bt_time = time.time() - start_time
    
    # BST insertion
    bst_test = BinarySearchTree()
    start_time = time.time()
    for data in random_data:
        bst_test.insert(data)
    bst_time = time.time() - start_time
    
    print(f"Insertion of {n} elements:")
    print(f"Binary Tree: {bt_time:.4f} seconds")
    print(f"BST:         {bst_time:.4f} seconds")
    
    # Search performance
    search_targets = random.sample(random_data, 100)
    
    # Binary Tree search
    start_time = time.time()
    for target in search_targets:
        bt_test.search(target)
    bt_search_time = time.time() - start_time
    
    # BST search
    start_time = time.time()
    for target in search_targets:
        bst_test.search(target)
    bst_search_time = time.time() - start_time
    
    print(f"\nSearch for 100 elements:")
    print(f"Binary Tree: {bt_search_time:.4f} seconds")
    print(f"BST:         {bst_search_time:.4f} seconds")
    
    print("\nTree operations completed successfully!")
