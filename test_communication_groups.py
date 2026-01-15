#!/usr/bin/env python3
# Comprehensive test suite for countIsolatedCommunicationGroups

def countIsolatedCommunicationGroups(links, n):
    """
    Count the number of connected components (isolated communication groups)
    in a graph with n nodes and bidirectional links.
    
    Uses Union-Find (Disjoint Set Union) for efficient component counting.
    Time: O(n + m * α(n)) where m = len(links), α = inverse Ackermann (nearly constant)
    Space: O(n)
    """
    # Initialize parent array for Union-Find
    parent = list(range(n))
    rank = [0] * n
    
    def find(x):
        """Find the root parent with path compression."""
        if parent[x] != x:
            parent[x] = find(parent[x])  # Path compression
        return parent[x]
    
    def union(x, y):
        """Union two components by rank."""
        root_x = find(x)
        root_y = find(y)
        
        if root_x == root_y:
            return  # Already in same component
        
        # Union by rank
        if rank[root_x] < rank[root_y]:
            parent[root_x] = root_y
        elif rank[root_x] > rank[root_y]:
            parent[root_y] = root_x
        else:
            parent[root_y] = root_x
            rank[root_x] += 1
    
    # Process each link to union connected nodes
    for link in links:
        union(link[0], link[1])
    
    # Count unique root parents (number of components)
    components = len(set(find(i) for i in range(n)))
    return components

print("countIsolatedCommunicationGroups - Comprehensive Tests")
print("=" * 70)

tests = []

# Test 1: Basic - two separate groups [0,1] and [2,3]
result = countIsolatedCommunicationGroups([[0, 1], [2, 3]], 4)
expected = 2
tests.append((result, expected, "Two separate groups [0,1] and [2,3]"))

# Test 2: No links - all isolated
result = countIsolatedCommunicationGroups([], 4)
expected = 4
tests.append((result, expected, "Empty links, 4 isolated nodes"))

# Test 3: All connected - one component
result = countIsolatedCommunicationGroups([[0, 1], [1, 2], [2, 3]], 4)
expected = 1
tests.append((result, expected, "Linear chain connects all 4 nodes"))

# Test 4: Single node
result = countIsolatedCommunicationGroups([], 1)
expected = 1
tests.append((result, expected, "Single node, no links"))

# Test 5: Three groups with complex links
result = countIsolatedCommunicationGroups([[0, 1], [1, 2], [4, 5]], 6)
expected = 3
tests.append((result, expected, "Group [0,1,2], [4,5], isolated [3]"))

# Test 6: Cyclic connections
result = countIsolatedCommunicationGroups([[0, 1], [1, 2], [2, 0]], 3)
expected = 1
tests.append((result, expected, "Cyclic triangle [0,1,2]"))

# Test 7: Large isolated pairs
result = countIsolatedCommunicationGroups([[0, 1], [2, 3], [4, 5], [6, 7]], 8)
expected = 4
tests.append((result, expected, "Four isolated pairs"))

# Test 8: Complete graph
result = countIsolatedCommunicationGroups([[0, 1], [0, 2], [1, 2]], 3)
expected = 1
tests.append((result, expected, "Complete triangle all connected"))

# Test 9: Star graph (one center connects to all)
result = countIsolatedCommunicationGroups([[0, 1], [0, 2], [0, 3], [0, 4]], 5)
expected = 1
tests.append((result, expected, "Star: node 0 connects to 1,2,3,4"))

# Test 10: Two separate stars
result = countIsolatedCommunicationGroups([[0, 1], [0, 2], [3, 4], [3, 5]], 6)
expected = 2
tests.append((result, expected, "Two separate stars: (0 connects 1,2) and (3 connects 4,5)"))

# Test 11: Long chain
result = countIsolatedCommunicationGroups([[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], 6)
expected = 1
tests.append((result, expected, "Long chain 0-1-2-3-4-5"))

# Test 12: Two chains
result = countIsolatedCommunicationGroups([[0, 1], [1, 2], [3, 4], [4, 5]], 6)
expected = 2
tests.append((result, expected, "Two chains: 0-1-2 and 3-4-5"))

# Test 13: Bridge connecting two groups
result = countIsolatedCommunicationGroups([[0, 1], [1, 2], [2, 3], [3, 4], [4, 5]], 6)
expected = 1
tests.append((result, expected, "Single bridge connects 0-1-2 to 3-4-5"))

# Test 14: Redundant links (same component)
result = countIsolatedCommunicationGroups([[0, 1], [0, 1], [1, 2]], 3)
expected = 1
tests.append((result, expected, "Redundant link [0,1] appears twice"))

# Test 15: Large sparse graph
result = countIsolatedCommunicationGroups([[0, 5], [1, 2]], 10)
expected = 8
tests.append((result, expected, "10 nodes, only 2 links: group[0,5], [1,2], 6 isolated"))

# Test 16: Complex multi-link component
result = countIsolatedCommunicationGroups([[0, 1], [1, 2], [2, 3], [3, 0], [4, 5]], 6)
expected = 2
tests.append((result, expected, "Cycle [0,1,2,3] and pair [4,5]"))

# Test 17: Transitive connections
result = countIsolatedCommunicationGroups([[0, 1], [1, 2], [2, 3], [3, 4]], 5)
expected = 1
tests.append((result, expected, "Transitive chain: 0 connects to 1, 1 to 2, etc."))

# Test 18: Three isolated single nodes and one pair
result = countIsolatedCommunicationGroups([[3, 4]], 5)
expected = 4
tests.append((result, expected, "One pair [3,4] and three isolated nodes [0], [1], [2]"))

# Test 19: All to first node
result = countIsolatedCommunicationGroups([[0, 1], [0, 2], [0, 3], [0, 4], [0, 5]], 6)
expected = 1
tests.append((result, expected, "All nodes connected to node 0"))

# Test 20: Two disconnected complete graphs K3 and K2
result = countIsolatedCommunicationGroups([[0, 1], [1, 2], [0, 2], [3, 4]], 5)
expected = 2
tests.append((result, expected, "Triangle [0,1,2] and pair [3,4]"))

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
