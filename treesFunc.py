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
counter = []
counter.append(1)
def buildPerfectBinaryTree(h, c):
    if h == 0:
        return None
    value = str(h) + '-' + str(c[0])
    node = TreeNode(value)
    c[0] += 1
    node.left = buildPerfectBinaryTree(h -1, c)
    node.right = buildPerfectBinaryTree(h - 1, c)
    return node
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
def preOrder(node):
    """Recursive preorder traversal of the binary tree."""
    if node is None:
        return []
    
    result = []
    result.append(node.value)  # Visit root
    result.extend(preOrder(node.left))  # Traverse left subtree
    result.extend(preOrder(node.right))  # Traverse right subtree
    return result

def inOrder(node):
    """Recursive inorder traversal of the binary tree."""
    if node is None:
        return []
    
    result = []
    result.extend(inOrder(node.left))  # Traverse left subtree
    result.append(node.value)  # Visit root
    result.extend(inOrder(node.right))  # Traverse right subtree
    return result
def postOrder(node):
    """Recursive postorder traversal of the binary tree."""
    if node is None:
        return []
    
    result = []
    result.extend(postOrder(node.left))  # Traverse left subtree
    result.extend(postOrder(node.right))  # Traverse right subtree
    result.append(node.value)  # Visit root
    return result
def preOrderIterate(root):
    result = []
    stack = []
    curr = root
    while curr or stack:
        if curr:
            result.append(curr.value)
            stack.append(curr.right)
            curr = curr.left
        else:
            curr = stack.pop()
    return result
def inOrderIterate(root):
    result = []
    stack = []
    curr = root
    while curr or stack:
        if curr:
            stack.append(curr)
            curr = curr.left
        else:
            curr = stack.pop()
            result.append(curr.value)
            curr = curr.right
    return result
def postOrderIterate(root):
    result = []
    stack = []
    curr = root
    while curr or stack:
        if curr:
            result.append(curr.value)
            stack.append(curr)
            curr = curr.right
        else:
            curr = stack.pop()
            curr = curr.left
    result.reverse()
    return result
from collections import deque
def levelOrderIterateDeque(root):
    result = []
    q = deque()
    q.append(root)
    while q:
        node = q.popleft()
        result.append(node.value)
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    return result

from queue import Queue
def levelOrderIterate(root):
    result = []
    q = Queue()
    q.put(root)
    qsz = q.qsize()
    i = 0
    while i < qsz:
        node = q.get()
        result.append(node.value)
        if node.left:
            q.put(node.left)
        if node.right:
            q.put(node.right)
        qsz = q.qsize()
    return result
def heightTopDown(node, depth):
    if node is None:
        return depth
    left_depth = heightTopDown(node.left, depth + 1)
    right_depth = heightTopDown(node.right, depth + 1)
    return max(left_depth, right_depth)
def heightBottomUp(node):
    if node is None:
        return 0
    left_depth = heightBottomUp(node.left)
    right_depth = heightBottomUp(node.right)
    return max(left_depth, right_depth) + 1
# Example usage
if __name__ == "__main__":
    # Build a sample tree:
    root = create_perfect_binary_tree(4)  # Height 3 perfect binary tree
    printTree(root)
    root = buildPerfectBinaryTree(4, counter)
    printTree(root)
    print("Recursive preorder:", preOrder(root))
    print("Recursive inorder:", inOrder(root))
    print("Recursive postorder:", postOrder(root))
    print("Iterative preorder:", preOrderIterate(root))
    print("Iterative inorder:", inOrderIterate(root))
    print("Iterative postorder:", postOrderIterate(root))
    print("Iterative level order:", levelOrderIterate(root))
    print("Max depth of tree (top-down):", heightTopDown(root, 0))
    print("Max depth of tree (bottom-up):", heightBottomUp(root))
