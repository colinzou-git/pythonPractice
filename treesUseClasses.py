# Tree traversal - Preorder
class TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None

"""Print the tree in a visually indented format (sideways)."""
def printTree(node, prefix="", is_left=True):
    if node is not None:
        printTree(node.right, prefix + ("│   " if is_left else "    "), 
        False)
        print(prefix + ("└── " if is_left else "┌── ") + str(node.
        value))
        printTree(node.left, prefix + ("    " if is_left else "│   "), 
        True)

class PreorderTraversal:
    """Traverse tree nodes in preorder: Root -> Left -> Right"""    
    def __init__(self, root):
        self.root = root
    
    def traverse_recursive(self):
        """Recursive preorder traversal"""
        result = []
        self._preorder_helper(self.root, result)
        return result
    
    def _preorder_helper(self, node, result):
        """Helper function for recursive preorder"""
        if node is None:
            return
        
        # Visit root first
        result.append(node.value)
        # Then traverse left subtree
        self._preorder_helper(node.left, result)
        # Then traverse right subtree
        self._preorder_helper(node.right, result)
    
    def traverse_iterative(self):
        """Iterative preorder traversal using stack"""
        if self.root is None:
            return []
        
        result = []
        stack = [self.root]
        
        while stack:
            node = stack.pop()
            result.append(node.value)
            
            # Push right first, then left (stack is LIFO)
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
        
        return result
    
    def traverse_generator(self):
        """Generator for preorder traversal"""
        yield from self._preorder_generator(self.root)
    
    def _preorder_generator(self, node):
        """Helper generator for preorder traversal"""
        if node is None:
            return
        
        yield node.value
        yield from self._preorder_generator(node.left)
        yield from self._preorder_generator(node.right)


class PostorderTraversal:
    """Traverse tree nodes in postorder: Left -> Right -> Root"""
    
    def __init__(self, root):
        self.root = root
    
    def traverse_recursive(self):
        """Recursive postorder traversal"""
        result = []
        self._postorder_helper(self.root, result)
        return result
    
    def _postorder_helper(self, node, result):
        """Helper function for recursive postorder"""
        if node is None:
            return
        
        # Traverse left subtree first
        self._postorder_helper(node.left, result)
        # Then traverse right subtree
        self._postorder_helper(node.right, result)
        # Visit root last
        result.append(node.value)
    
    def traverse_iterative(self):
        """Iterative postorder traversal using two stacks"""
        if self.root is None:
            return []
        
        result = []
        stack1 = [self.root]
        stack2 = []
        
        while stack1:
            node = stack1.pop()
            stack2.append(node)
            
            if node.left:
                stack1.append(node.left)
            if node.right:
                stack1.append(node.right)
        
        while stack2:
            result.append(stack2.pop().value)
        
        return result
    
    def traverse_generator(self):
        """Generator for postorder traversal"""
        yield from self._postorder_generator(self.root)
    
    def _postorder_generator(self, node):
        """Helper generator for postorder traversal"""
        if node is None:
            return
        
        yield from self._postorder_generator(node.left)
        yield from self._postorder_generator(node.right)
        yield node.value
    
def create_perfect_binary_tree(height):
    """Create a perfect binary tree of given height."""
    counter = [1]  # Use list to allow modification in nested function
    
    def build(h):
        if h == 0:
            return None
        node = TreeNode(counter[0])
        counter[0] += 1
        node.left = build(h - 1)
        node.right = build(h - 1)
        return node
    
    return build(height)

# Example usage
if __name__ == "__main__":
    # Build a sample tree:
    root = create_perfect_binary_tree(4)  # Height 3 perfect binary tree
    # Create traversal object
    traversal = PreorderTraversal(root)
    
    # Test recursive preorder
    print("Recursive preorder:", traversal.traverse_recursive())
    # Output: [1, 2, 4, 5, 3]
    
    # Test iterative preorder
    print("Iterative preorder:", traversal.traverse_iterative())
    # Output: [1, 2, 4, 5, 3]
    
    # Test generator preorder
    print("Generator preorder:", list(traversal.traverse_generator()))
    # Output: [1, 2, 4, 5, 3]

    print("\nTree shape:")
    printTree(traversal.root, "", True)
   
    # Test PostorderTraversal
    print("\n" + "="*50)
    print("POSTORDER TRAVERSAL")
    print("="*50)
    
    postorder = PostorderTraversal(root)
    
    print("Recursive postorder:", postorder.traverse_recursive())
    print("Iterative postorder:", postorder.traverse_iterative())
    print("Generator postorder:", list(postorder.traverse_generator()))
