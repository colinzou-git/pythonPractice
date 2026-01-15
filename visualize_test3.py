#!/usr/bin/env python3
# Detailed visualization of Test #3: Two Nodes with Right Child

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

# Test #3: Two Nodes with Right Child
print("=" * 80)
print("TEST #3: TWO NODES WITH RIGHT CHILD - DETAILED VISUALIZATION")
print("=" * 80)

values = [3, 5]
leftChild = [-1, -1]
rightChild = [1, -1]

print("\n📊 INPUT DATA:")
print("-" * 80)
print(f"  values:     {values}")
print(f"  leftChild:  {leftChild}")
print(f"  rightChild: {rightChild}")

print("\n🔍 ANALYSIS:")
print("-" * 80)
print("Step 1: Identify child nodes")
print("  - Node 0: leftChild[-1] = -1 (no left child), rightChild[1] = 1")
print("  - Node 1: leftChild[-1] = -1 (no left child), rightChild[-1] = -1 (no right)")
print("  - Child set: {1}")

print("\nStep 2: Find root (node that is NOT a child)")
print("  - Node 0: NOT in child set → ROOT ✓")
print("  - Node 1: IS in child set (it's the right child of node 0)")

print("\nStep 3: Build tree structure")
print("  - Root is Node 0 with value 3")
print("  - Node 0 has no left child")
print("  - Node 0 has right child: Node 1 with value 5")

print("\n🌳 TREE STRUCTURE:")
print("-" * 80)
print("""
        Node 0
        Value: 3
        Index: 0
          |
          └─── Right child
                Node 1
                Value: 5
                Index: 1
                (No children)
""")

print("\n📏 HEIGHT CALCULATION (DFS from root):")
print("-" * 80)
print("  Height(Node 1) = 1 (leaf node)")
print("  Height(Node 0) = 1 + max(Height(left), Height(right))")
print("                 = 1 + max(0, 1)")
print("                 = 1 + 1")
print("                 = 2")

height = getBinarySearchTreeHeight(values, leftChild, rightChild)
print(f"\n✓ FINAL HEIGHT: {height}")

print("\n📋 ASCII REPRESENTATION:")
print("-" * 80)
print("""
       3
        \\
         5
""")

print("\n📊 PATH FROM ROOT TO LEAF:")
print("-" * 80)
print("  Root (3) → Right child (5) → [Leaf]")
print("  Path length: 2 nodes")
print("  Therefore, height = 2")

print("\n💡 KEY OBSERVATIONS:")
print("-" * 80)
print("  • This is a skewed tree (all nodes go to the right)")
print("  • No left subtree exists (all left children are -1)")
print("  • The tree forms a linear chain: 3 → 5")
print("  • Height = number of nodes in the longest path from root to leaf")
print("  • For 2 nodes in a chain, height = 2")

print("\n" + "=" * 80)
