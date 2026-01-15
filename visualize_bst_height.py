#!/usr/bin/env python3
# BST Height Test Visualization

def getBinarySearchTreeHeight(values, leftChild, rightChild):
    """Calculate the height of a binary search tree represented by three arrays."""
    if not values or len(values) == 0:
        return 0
    
    is_child = set()
    for left in leftChild:
        if left != -1:
            is_child.add(left)
    for right in rightChild:
        if right != -1:
            is_child.add(right)
    
    root = -1
    for i in range(len(values)):
        if i not in is_child:
            root = i
            break
    
    if root == -1:
        return 0
    
    def dfs(node_idx):
        if node_idx == -1:
            return 0
        left_height = dfs(leftChild[node_idx])
        right_height = dfs(rightChild[node_idx])
        return 1 + max(left_height, right_height)
    
    return dfs(root)

def visualize_tree(values, leftChild, rightChild, test_name):
    """Visualize a binary tree structure in ASCII art."""
    if not values:
        print(f"\n{test_name}")
        print("Empty tree (height = 0)")
        return
    
    # Find root
    is_child = set()
    for left in leftChild:
        if left != -1:
            is_child.add(left)
    for right in rightChild:
        if right != -1:
            is_child.add(right)
    
    root = -1
    for i in range(len(values)):
        if i not in is_child:
            root = i
            break
    
    height = getBinarySearchTreeHeight(values, leftChild, rightChild)
    
    print(f"\n{test_name}")
    print(f"Height: {height}")
    print("-" * 50)
    
    # Build tree structure
    def build_tree_string(node_idx, prefix="", is_tail=True):
        if node_idx == -1:
            return ""
        
        val = values[node_idx]
        
        # Current node
        result = prefix
        result += "└── " if is_tail else "├── "
        result += f"[{node_idx}]: {val}\n"
        
        left = leftChild[node_idx]
        right = rightChild[node_idx]
        
        # Determine children
        children = []
        if left != -1:
            children.append((left, "L"))
        if right != -1:
            children.append((right, "R"))
        
        # Add children
        for i, (child_idx, direction) in enumerate(children):
            is_last = (i == len(children) - 1)
            extension = "    " if is_tail else "│   "
            result += build_tree_string(child_idx, prefix + extension, is_last)
        
        return result
    
    if root != -1:
        # Print root
        print(f"Root [0]: {values[root]}")
        
        # Print children
        left = leftChild[root]
        right = rightChild[root]
        
        children = []
        if left != -1:
            children.append((left, "LEFT"))
        if right != -1:
            children.append((right, "RIGHT"))
        
        for i, (child_idx, direction) in enumerate(children):
            is_last = (i == len(children) - 1)
            print(build_tree_string(child_idx, "", is_last), end="")

# Test cases
print("=" * 70)
print("BST HEIGHT TEST CASE VISUALIZATIONS")
print("=" * 70)

# Test 1: Single node
visualize_tree([10], [-1], [-1], "Test 1: Single Node")

# Test 2: Two nodes with left child
visualize_tree([5, 3], [1, -1], [-1, -1], "Test 2: Two Nodes (Left Child)")

# Test 3: Two nodes with right child
visualize_tree([3, 5], [-1, -1], [1, -1], "Test 3: Two Nodes (Right Child)")

# Test 4: Balanced tree (7 nodes - perfect binary tree)
visualize_tree(
    [4, 2, 6, 1, 3, 5, 7],
    [1, 3, 5, -1, -1, -1, -1],
    [2, 4, 6, -1, -1, -1, -1],
    "Test 4: Balanced Tree (7 Nodes - Perfect Binary Tree)"
)

# Test 5: Empty tree
visualize_tree([], [], [], "Test 5: Empty Tree")

# Test 6: Skewed right (4 nodes)
visualize_tree(
    [1, 2, 3, 4],
    [-1, -1, -1, -1],
    [1, 2, 3, -1],
    "Test 6: Skewed Right (4 Nodes - Linear Chain)"
)

# Test 7: Skewed left (4 nodes)
visualize_tree(
    [4, 3, 2, 1],
    [1, 2, 3, -1],
    [-1, -1, -1, -1],
    "Test 7: Skewed Left (4 Nodes - Linear Chain)"
)

# Test 8: Three-node complete tree
visualize_tree(
    [2, 1, 3],
    [1, -1, -1],
    [2, -1, -1],
    "Test 8: Three-Node Complete Tree"
)

# Test 9: Five-node unbalanced tree
visualize_tree(
    [3, 1, 5, 0, 2],
    [1, 3, -1, -1, -1],
    [2, 4, -1, -1, -1],
    "Test 9: Five-Node Unbalanced Tree"
)

# Test 10: Six-node tree
visualize_tree(
    [3, 1, 5, 0, 2, 4],
    [1, 3, -1, -1, -1, -1],
    [2, 4, 5, -1, -1, -1],
    "Test 10: Six-Node Tree"
)

# Test 11: Seven-node perfect tree
visualize_tree(
    [8, 4, 12, 2, 6, 10, 14],
    [1, 3, 5, -1, -1, -1, -1],
    [2, 4, 6, -1, -1, -1, -1],
    "Test 11: Seven-Node Perfect Tree"
)

# Test 13: Deep left subtree
visualize_tree(
    [5, 4, 6, 3, -1, -1, -1],
    [1, 3, -1, -1, -1, -1, -1],
    [2, -1, -1, -1, -1, -1, -1],
    "Test 13: Deep Left Subtree"
)

# Test 15: Mixed children tree
visualize_tree(
    [5, 3, 7, 1, -1, -1, -1],
    [1, 3, -1, -1, -1, -1, -1],
    [2, -1, -1, -1, -1, -1, -1],
    "Test 15: Mixed Children Tree"
)

# Test 20: Complex 11-node tree
visualize_tree(
    [50, 25, 75, 12, 37, 62, 87, 6, 18, 31, 43],
    [1, 3, 5, 7, 9, -1, -1, -1, -1, -1, -1],
    [2, 4, 6, 8, 10, -1, -1, -1, -1, -1, -1],
    "Test 20: Complex 11-Node Tree (Nearly Perfect)"
)

print("\n" + "=" * 70)
print("SUMMARY TABLE")
print("=" * 70)
print(f"{'Test':<8} {'Description':<35} {'Nodes':<8} {'Height':<8}")
print("-" * 70)

test_cases = [
    (1, "Single Node", [10], [-1], [-1]),
    (2, "Two Nodes (Left)", [5, 3], [1, -1], [-1, -1]),
    (3, "Two Nodes (Right)", [3, 5], [-1, -1], [1, -1]),
    (4, "Balanced (7 nodes)", [4, 2, 6, 1, 3, 5, 7], [1, 3, 5, -1, -1, -1, -1], [2, 4, 6, -1, -1, -1, -1]),
    (5, "Empty Tree", [], [], []),
    (6, "Skewed Right (4)", [1, 2, 3, 4], [-1, -1, -1, -1], [1, 2, 3, -1]),
    (7, "Skewed Left (4)", [4, 3, 2, 1], [1, 2, 3, -1], [-1, -1, -1, -1]),
    (8, "Three-Node Tree", [2, 1, 3], [1, -1, -1], [2, -1, -1]),
    (9, "Unbalanced (5)", [3, 1, 5, 0, 2], [1, 3, -1, -1, -1], [2, 4, -1, -1, -1]),
    (10, "Six-Node Tree", [3, 1, 5, 0, 2, 4], [1, 3, -1, -1, -1, -1], [2, 4, 5, -1, -1, -1]),
    (11, "Perfect (7 nodes)", [8, 4, 12, 2, 6, 10, 14], [1, 3, 5, -1, -1, -1, -1], [2, 4, 6, -1, -1, -1, -1]),
    (13, "Deep Left", [5, 4, 6, 3, -1, -1, -1], [1, 3, -1, -1, -1, -1, -1], [2, -1, -1, -1, -1, -1, -1]),
    (15, "Mixed Children", [5, 3, 7, 1, -1, -1, -1], [1, 3, -1, -1, -1, -1, -1], [2, -1, -1, -1, -1, -1, -1]),
    (20, "Complex (11)", [50, 25, 75, 12, 37, 62, 87, 6, 18, 31, 43], [1, 3, 5, 7, 9, -1, -1, -1, -1, -1, -1], [2, 4, 6, 8, 10, -1, -1, -1, -1, -1, -1]),
]

for test_num, desc, vals, left, right in test_cases:
    height = getBinarySearchTreeHeight(vals, left, right)
    nodes = len(vals)
    print(f"{test_num:<8} {desc:<35} {nodes:<8} {height:<8}")

print("=" * 70)
