#!/usr/bin/env python3
# Detailed visualization of Test 3: Balanced tree (8 nodes)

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

# Test 3: Balanced tree (8 nodes)
print("=" * 90)
print("TEST #3: BALANCED TREE (8 NODES) - DETAILED VISUALIZATION")
print("=" * 90)

values = [4, 2, 6, 1, 3, 5, 7, 8]
leftChild = [1, 3, 5, -1, -1, -1, -1, -1]
rightChild = [2, 4, 6, -1, -1, -1, -1, -1]

print("\n📊 INPUT DATA:")
print("-" * 90)
print(f"  values:     {values}")
print(f"  leftChild:  {leftChild}")
print(f"  rightChild: {rightChild}")
print()
print("  Index Mapping:")
for i, val in enumerate(values):
    print(f"    Index {i} → Value {val}")

print("\n🔍 ANALYSIS:")
print("-" * 90)
print("Step 1: Identify parent-child relationships")
print("  Node 0 (value 4): left=1 (value 2), right=2 (value 6)")
print("  Node 1 (value 2): left=3 (value 1), right=4 (value 3)")
print("  Node 2 (value 6): left=5 (value 5), right=6 (value 7)")
print("  Node 3 (value 1): no children")
print("  Node 4 (value 3): no children")
print("  Node 5 (value 5): no children")
print("  Node 6 (value 7): no children")
print("  Node 7 (value 8): no children (UNUSED in tree structure)")

print("\nStep 2: Identify child set")
is_child = set()
for left in leftChild:
    if left != -1:
        is_child.add(left)
for right in rightChild:
    if right != -1:
        is_child.add(right)
print(f"  Children indices: {sorted(is_child)}")
print(f"  Nodes that are children: {[f'{i} (value {values[i]})' for i in sorted(is_child)]}")

print("\nStep 3: Find root (node NOT in child set)")
print(f"  Node 0 (value 4): NOT in child set → ROOT ✓")
print(f"  Nodes 1-6: ALL in child set → NOT roots")

print("\n🌳 COMPLETE TREE STRUCTURE:")
print("-" * 90)
print("""
                        4 (Index 0)
                       /          \\
                      /            \\
                   2 (1)           6 (2)
                  /    \\          /    \\
                 /      \\        /      \\
              1(3)    3(4)   5(5)    7(6)
             (leaf)  (leaf) (leaf)  (leaf)
""")

print("Legend: Value (Index)")
print("Note: Index 7 with value 8 is not connected to the tree")

print("\n📏 HEIGHT CALCULATION (DFS from root):")
print("-" * 90)
print("Starting from root (Index 0, value 4):")
print()
print("  Height(3) = 0 (Index 3 is -1 in both children arrays)")
print("  Height(4) = 0 (Index 4 is -1 in both children arrays)")
print("  Height(1) = 1 + max(Height(3), Height(4))")
print("            = 1 + max(0, 0) = 1")
print()
print("  Height(5) = 0 (Index 5 is -1 in both children arrays)")
print("  Height(6) = 0 (Index 6 is -1 in both children arrays)")
print("  Height(2) = 1 + max(Height(5), Height(6))")
print("            = 1 + max(0, 0) = 1")
print()
print("  Height(0) = 1 + max(Height(1), Height(2))")
print("            = 1 + max(1, 1)")
print("            = 1 + 1 = 2")

height = getBinarySearchTreeHeight(values, leftChild, rightChild)
print(f"\n✓ FINAL HEIGHT: {height}")

print("\n📊 TREE PROPERTIES:")
print("-" * 90)
print(f"  Number of nodes: 7 (indices 0-6 are used)")
print(f"  Unused indices: 7")
print(f"  Tree height: {height}")
print(f"  Root value: 4")
print(f"  Leaf nodes: 1, 3, 5, 7 (indices 3, 4, 5, 6)")
print(f"  Internal nodes: 4, 2, 6 (indices 0, 1, 2)")

print("\n🌳 LEVEL-BY-LEVEL BREAKDOWN:")
print("-" * 90)
print("  Level 0 (Root):     4")
print("  Level 1:           2, 6")
print("  Level 2:         1, 3, 5, 7")
print(f"  Height = {height} (longest path: Root → Level 1 → Level 2)")

print("\n💡 WHY THIS IS A BALANCED TREE:")
print("-" * 90)
print("  ✓ Left subtree height = 1 (has nodes at levels 0 and 1)")
print("  ✓ Right subtree height = 1 (has nodes at levels 0 and 1)")
print("  ✓ Both subtrees have equal height → PERFECTLY BALANCED")
print("  ✓ All leaf nodes are at the same depth (Level 2)")
print("  ✓ This is a PERFECT BINARY TREE")

print("\n" + "=" * 90)
