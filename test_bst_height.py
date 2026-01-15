#!/usr/bin/env python3
# Comprehensive test suite for getBinarySearchTreeHeight

def getBinarySearchTreeHeight(values, leftChild, rightChild):
    """
    Calculate the height of a binary search tree represented by three arrays.
    Height is the number of nodes along the longest path from root to leaf.
    
    Args:
        values: List of node values
        leftChild: List where leftChild[i] is index of left child of node i, or -1
        rightChild: List where rightChild[i] is index of right child of node i, or -1
    
    Returns:
        Height of the tree (0 if empty, 1 if single node)
    """
    if not values or len(values) == 0:
        return 0
    
    # Find the root node (node that is not a child of any other node)
    is_child = set()
    for left in leftChild:
        if left != -1:
            is_child.add(left)
    for right in rightChild:
        if right != -1:
            is_child.add(right)
    
    # Find root: the node that is not a child of anyone
    root = -1
    for i in range(len(values)):
        if i not in is_child:
            root = i
            break
    
    # If no root found (shouldn't happen with valid input), return 0
    if root == -1:
        return 0
    
    # Calculate height using DFS from root
    def dfs(node_idx):
        """
        Return the height of subtree rooted at node_idx.
        Height = 1 + max(left_height, right_height)
        """
        if node_idx == -1:
            return 0
        
        left_height = dfs(leftChild[node_idx])
        right_height = dfs(rightChild[node_idx])
        
        return 1 + max(left_height, right_height)
    
    return dfs(root)

print("getBinarySearchTreeHeight - Comprehensive Tests")
print("=" * 70)

tests = []

# Test 1: Single node
values = [10]
leftChild = [-1]
rightChild = [-1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 1
tests.append((result, expected, "Single node"))

# Test 2: Two nodes - root with left child
values = [5, 3]
leftChild = [1, -1]
rightChild = [-1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 2
tests.append((result, expected, "Root with left child"))

# Test 3: Two nodes - root with right child
values = [3, 5]
leftChild = [-1, -1]
rightChild = [1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 2
tests.append((result, expected, "Root with right child"))

# Test 4: Balanced tree (7 nodes - perfect binary tree)
values = [4, 2, 6, 1, 3, 5, 7]
leftChild = [1, 3, 5, -1, -1, -1, -1]
rightChild = [2, 4, 6, -1, -1, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 3
tests.append((result, expected, "Balanced tree (7 nodes)"))

# Test 5: Empty tree
values = []
leftChild = []
rightChild = []
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 0
tests.append((result, expected, "Empty tree"))

# Test 6: Skewed right (linear right chain)
values = [1, 2, 3, 4]
leftChild = [-1, -1, -1, -1]
rightChild = [1, 2, 3, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 4
tests.append((result, expected, "Skewed right tree (4 nodes)"))

# Test 7: Skewed left (linear left chain)
values = [4, 3, 2, 1]
leftChild = [1, 2, 3, -1]
rightChild = [-1, -1, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 4
tests.append((result, expected, "Skewed left tree (4 nodes)"))

# Test 8: Three nodes - complete tree
values = [2, 1, 3]
leftChild = [1, -1, -1]
rightChild = [2, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 2
tests.append((result, expected, "Three-node complete tree"))

# Test 9: Five nodes - unbalanced (deeper left)
values = [3, 1, 5, 0, 2]
leftChild = [1, 3, -1, -1, -1]
rightChild = [2, 4, -1, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 3
tests.append((result, expected, "Five-node unbalanced tree"))

# Test 10: Six nodes - balanced
values = [3, 1, 5, 0, 2, 4]
leftChild = [1, 3, -1, -1, -1, -1]
rightChild = [2, 4, 5, -1, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 3
tests.append((result, expected, "Six-node tree"))

# Test 11: Eight nodes - balanced binary tree
values = [8, 4, 12, 2, 6, 10, 14]
leftChild = [1, 3, 5, -1, -1, -1, -1]
rightChild = [2, 4, 6, -1, -1, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 3
tests.append((result, expected, "Seven-node perfect tree"))

# Test 12: Root not at index 0
values = [2, 1, 3]
leftChild = [1, -1, -1]
rightChild = [2, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 2
tests.append((result, expected, "Root at index 0 (standard)"))

# Test 13: Deep left subtree
values = [5, 4, 6, 3, -1, -1, -1]
leftChild = [1, 3, -1, -1, -1, -1, -1]
rightChild = [2, -1, -1, -1, -1, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 3
tests.append((result, expected, "Deep left subtree"))

# Test 14: Deep right subtree (chain of 5 nodes)
# Root (0) -> right (1) -> right (2) -> right (3) -> right (4)
values = [1, 2, 3, 4, 5]
leftChild = [-1, -1, -1, -1, -1]
rightChild = [1, 2, 3, 4, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 5
tests.append((result, expected, "Deep right subtree (5 nodes)"))

# Test 15: All left children except root has both
values = [5, 3, 7, 1, -1, -1, -1]
leftChild = [1, 3, -1, -1, -1, -1, -1]
rightChild = [2, -1, -1, -1, -1, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 3
tests.append((result, expected, "Mixed children tree"))

# Test 16: Perfect binary tree (15 nodes - 4 levels)
# Level 0: node 0
# Level 1: nodes 1, 2
# Level 2: nodes 3, 4, 5, 6
# Level 3: nodes 7-14
values = list(range(1, 16))
leftChild = [1, 3, 5, 7, 9, 11, 13, -1, -1, -1, -1, -1, -1, -1, -1]
rightChild = [2, 4, 6, 8, 10, 12, 14, -1, -1, -1, -1, -1, -1, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 4
tests.append((result, expected, "Perfect binary tree (15 nodes)"))

# Test 17: Zigzag tree (alternating left-right)
values = [8, 4, 12, 2, 6, 10, 14]
leftChild = [1, 3, 5, -1, -1, -1, -1]
rightChild = [2, 4, 6, -1, -1, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 3
tests.append((result, expected, "Balanced tree"))

# Test 18: Large skewed left
values = list(range(100, 0, -1))  # 100 down to 1
leftChild = list(range(1, 100)) + [-1]
rightChild = [-1] * 100
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 100
tests.append((result, expected, "Large skewed left (100 nodes)"))

# Test 19: Large skewed right
values = list(range(1, 101))  # 1 to 100
leftChild = [-1] * 100
rightChild = list(range(1, 100)) + [-1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 100
tests.append((result, expected, "Large skewed right (100 nodes)"))

# Test 20: Complex tree with 11 nodes
values = [50, 25, 75, 12, 37, 62, 87, 6, 18, 31, 43]
leftChild = [1, 3, 5, 7, 9, -1, -1, -1, -1, -1, -1]
rightChild = [2, 4, 6, 8, 10, -1, -1, -1, -1, -1, -1]
result = getBinarySearchTreeHeight(values, leftChild, rightChild)
expected = 4
tests.append((result, expected, "Complex 11-node tree"))

# Run all tests
passed = 0
failed = 0
for i, (result, expected, description) in enumerate(tests, 1):
    status = "PASS" if result == expected else "FAIL"
    if result == expected:
        passed += 1
    else:
        failed += 1
    print(f"Test {i:2d}: {status} | {description}")
    if status == "FAIL":
        print(f"         Got {result}, expected {expected}")

print("=" * 70)
print(f"Results: {passed}/{len(tests)} tests passed, {failed} failed")
if failed == 0:
    print("SUCCESS! All tests passed!")
