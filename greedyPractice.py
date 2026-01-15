import heapq

def dijkstra(graph, start):
    """
    Dijkstra's algorithm: Find shortest paths from start node to all other nodes.
    
    Args:
        graph: dict[str, list[tuple[str,int]]]
               Example: {"A":[("B",4),("C",1)], "B":[("D",1)], ...}
               Format: {node: [(neighbor, weight), ...]}
        start: Starting node
    
    Returns:
        dist: dict mapping each node to its shortest distance from start
        prev: dict mapping each node to its predecessor in the shortest path
              (used to reconstruct the actual path)
    
    Time Complexity: O((V + E) log V) where V = nodes, E = edges
    Space Complexity: O(V)
    """
    # Initialize all distances to infinity (unknown)
    dist = {node: float("inf") for node in graph}
    
    # Initialize all predecessors to None (no path yet)
    prev = {node: None for node in graph}
    
    # Distance to start node is 0
    dist[start] = 0

    # Priority queue (min-heap): stores (distance, node) tuples
    # Python's heapq is a min-heap, so smallest distance is always at front
    pq = [(0, start)]  # Start with (distance=0, node=start)
    
    # Track nodes that have been finalized (shortest path found)
    visited = set()

    # Process nodes in order of increasing distance from start
    while pq:
        # Pop the node with smallest distance (GREEDY CHOICE)
        # This guarantees we've found the shortest path to this node
        cur_dist, u = heapq.heappop(pq)
        if u in visited:
            continue    
        # Mark node as processed - its shortest path is now finalized
        visited.add(u)

        # RELAXATION: Check all neighbors of u
        # Try to find shorter paths by going through u
        for v, w in graph[u]:  # v = neighbor node, w = edge weight
            # Skip neighbors that are already finalized
            if v in visited:
                continue
            
            # Calculate distance to v going through u
            # new_dist = (distance to u) + (edge weight from u to v)
            new_dist = cur_dist + w
            
            # If this path to v is shorter than previously known path
            if new_dist < dist[v]:
                # Update the shortest distance to v
                dist[v] = new_dist
                
                # Update predecessor: to reach v optimally, come from u
                prev[v] = u
                
                # Add v to priority queue with its new distance
                # (May create duplicate entries, but that's OK - we handle it above)
                heapq.heappush(pq, (new_dist, v))

    # Return shortest distances and predecessors for path reconstruction
    return dist, prev

def reconstruct_path(prev, start, end):
    """
    Reconstruct the shortest path from start to end using predecessor information.
    
    Args:
        prev: dict mapping each node to its predecessor in the shortest path
              (returned by dijkstra function)
        start: Starting node
        end: Destination node
    
    Returns:
        List of nodes representing the path from start to end
        Empty list [] if end is unreachable from start
    
    Example:
        If prev = {A: None, B: A, C: A, D: C}
        reconstruct_path(prev, A, D) returns [A, C, D]
    """
    path = []
    cur = end
    
    # Walk backwards from end to start following predecessors
    # Build path in reverse order: end → ... → start
    while cur is not None:
        path.append(cur)      # Add current node to path
        cur = prev[cur]       # Move to predecessor
    
    # Reverse to get correct order: start → ... → end
    path.reverse()
    
    # Verify path actually starts at 'start' (end was reachable)
    if path and path[0] == start:
        return path
    
    # If path doesn't start with 'start', end was unreachable
    return []  # Not reachable

# ## Test Example - Shortest Path Problem
# 
# Graph visualization:
#     A --4--> B --1--> D
#     |        ^
#     1        |
#     |        2
#     v        |
#     C -------+
#     |
#     5
#     |
#     v
#     D
#
# Adjacency list representation:
# Each node maps to a list of (neighbor, edge_weight) tuples
graph = {
    "A": [("B", 4), ("C", 1)],   # A connects to B (weight 4), C (weight 1)
    "B": [("D", 1)],              # B connects to D (weight 1)
    "C": [("B", 2), ("D", 5)],   # C connects to B (weight 2), D (weight 5)
    "D": []                       # D has no outgoing edges
}

# Find shortest paths from A to all other nodes
dist, prev = dijkstra(graph, "A")

# Print results
print("distances to all nodes from A:", dist)
# Expected: {A: 0, B: 3, C: 1, D: 4}
# - A→A: 0 (starting point)
# - A→C: 1 (direct: A→C)
# - A→B: 3 (via C: A→C→B, total: 1+2=3)
# - A→D: 4 (via C and B: A→C→B→D, total: 1+2+1=4)

print("A -> D path:", reconstruct_path(prev, "A", "D"))
# Expected: [A, C, B, D]
# The actual sequence of nodes in the shortest path from A to D
############################################
# Kruskal's Algorithm: Minimum Spanning Tree (MST)
############################################

class DSU:
    """
    Disjoint Set Union (Union-Find) data structure.
    Used to track connected components and detect cycles in a graph.
    
    Key operations:
    - find(x): Find the root/representative of x's set
    - union(a, b): Merge the sets containing a and b
    
    Time Complexity: O(α(n)) per operation, where α is inverse Ackermann (nearly constant)
    """
    def __init__(self, n):
        """
        Initialize n disjoint sets (each node is its own parent initially).
        
        Args:
            n: Number of nodes (0 to n-1)
        """
        # parent[i] = parent of node i (initially each node is its own parent)
        self.parent = list(range(n))
        
        # rank[i] = approximate depth of tree rooted at i
        # Used for union by rank optimization
        self.rank = [0] * n

    def find(self, x):
        """
        Find the root (representative) of the set containing x.
        Uses path compression: makes all nodes on the path point directly to root.
        
        Args:
            x: Node to find root for
            
        Returns:
            Root of the set containing x
        """
        # Follow parent pointers until we reach the root (where parent[x] == x)
        while self.parent[x] != x:
            # PATH COMPRESSION: Make x point to its grandparent
            # This flattens the tree for faster future lookups
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, a, b):
        """
        Merge the sets containing a and b.
        Uses union by rank: attach smaller tree under root of larger tree.
        
        Args:
            a: Node in first set
            b: Node in second set
            
        Returns:
            True if sets were merged (a and b were in different sets)
            False if a and b were already in the same set (would create cycle)
        """
        # Find roots of both sets
        ra, rb = self.find(a), self.find(b)
        
        # If already in same set, merging would create a cycle
        if ra == rb:
            return False  # Cannot merge - would form a cycle
        
#        # UNION BY RANK: Attach smaller tree under larger tree
#        # This keeps the tree shallow for better performance
#        if self.rank[ra] < self.rank[rb]:
#            # Tree rooted at ra is smaller, make rb the parent
#            self.parent[ra] = rb
#        elif self.rank[ra] > self.rank[rb]:
#            # Tree rooted at rb is smaller, make ra the parent
#            self.parent[rb] = ra
#        else:
#            # Same rank: arbitrarily choose ra as parent, increase its rank
#            self.parent[rb] = ra
#            self.rank[ra] += 1
        
        return True  # Successfully merged
    def unionEasy(self, a, b):
        ra = self.find(a)
        rb = self.find(b)
        if ra == rb:
            return False
        self.parent[rb] = ra
        return True    

def kruskal_mst(n, edges):
    """
    Kruskal's algorithm: Find Minimum Spanning Tree (MST) of an undirected graph.
    
    A Minimum Spanning Tree connects all nodes with minimum total edge weight,
    using exactly n-1 edges (no cycles).
    
    Algorithm:
    1. Sort all edges by weight (ascending) - GREEDY choice
    2. Iterate through sorted edges
    3. Add edge to MST if it doesn't create a cycle (checked via Union-Find)
    4. Stop when we have n-1 edges (tree property)
    
    Args:
        n: Number of nodes (labeled 0 to n-1)
        edges: List of (weight, node_u, node_v) tuples representing undirected edges
               Example: [(1, 0, 1), (4, 0, 2), ...]
    
    Returns:
        mst_edges: List of edges in the MST as (u, v, weight) tuples
        total_weight: Sum of all edge weights in the MST
    
    Time Complexity: O(E log E) where E = number of edges
        - Sorting edges: O(E log E)
        - Union-Find operations: O(E × α(n)) ≈ O(E)
    Space Complexity: O(n) for DSU structure
    """
    # STEP 1: Sort edges by weight (GREEDY: always try smallest weight first)
    # This ensures we build the minimum weight spanning tree
    edges.sort()  # Sorts by first element of tuple (weight)
    
    # Initialize Union-Find to track connected components
    dsu = DSU(n)

    # Store MST edges and track total weight
    mst = []      # Selected edges forming the MST
    total = 0     # Sum of edge weights in MST

    # STEP 2: Process each edge in order of increasing weight
    for w, u, v in edges:
        # STEP 3: Try to add edge (u, v) to MST
        # union() returns True if u and v are in different components (no cycle)
        # union() returns False if u and v are already connected (would create cycle)
        if dsu.unionEasy(u, v):   # Can add this edge without creating a cycle
            # Add edge to MST
            mst.append((u, v, w))
            total += w
            
            # STEP 4: Early termination - MST has exactly n-1 edges
            # Once we have n-1 edges, all nodes are connected
            if len(mst) == n - 1:
                break

    return mst, total

# ## Test Example - Minimum Spanning Tree
#
# Graph with 4 nodes (0, 1, 2, 3) and undirected weighted edges:
#
#     0 ----1---- 1
#     |\         /|
#     | \       / |
#     4  \     /  2
#     |   \ 3 /   |
#     |    \ /    |
#     2 ----+---- 3
#          5
#
# Edge list format: (weight, node_u, node_v)
n = 4  # Number of nodes: 0, 1, 2, 3
edges = [
    (1, 0, 1),  # Edge 0-1 with weight 1
    (4, 0, 2),  # Edge 0-2 with weight 4
    (3, 1, 2),  # Edge 1-2 with weight 3
    (2, 1, 3),  # Edge 1-3 with weight 2
    (5, 2, 3),  # Edge 2-3 with weight 5
]

# Find the Minimum Spanning Tree
mst_edges, total = kruskal_mst(n, edges)

print("MST edges:", mst_edges)
# Expected: [(0, 1, 1), (1, 3, 2), (1, 2, 3)]
# Algorithm picks edges in order:
#   1. (0,1) weight 1 - smallest edge, connects 0 and 1
#   2. (1,3) weight 2 - connects node 3 to the tree
#   3. (1,2) weight 3 - connects node 2 to the tree
#   (Skips (0,2) weight 4 - would create cycle)
#   (Stops after 3 edges since n-1 = 3)

print("Total weight:", total)
# Expected: 6 (1 + 2 + 3)
# This is the minimum total weight to connect all 4 nodes

print("\n" + "=" * 80)
print("Testing kruskal_mst()")
print("=" * 80)

def test_kruskal_mst():
    # ----- Test 1: Basic MST (from above) -----
    print("\n--- Test 1: Basic 4-node graph ---")
    n1 = 4
    edges1 = [
        (1, 0, 1),
        (4, 0, 2),
        (3, 1, 2),
        (2, 1, 3),
        (5, 2, 3),
    ]
    mst1, total1 = kruskal_mst(n1, edges1)
    
    expected_mst1 = [(0, 1, 1), (1, 3, 2), (1, 2, 3)]
    expected_total1 = 6
    
    assert mst1 == expected_mst1, f"MST mismatch!\nGot: {mst1}\nExpected: {expected_mst1}"
    assert total1 == expected_total1, f"Total mismatch!\nGot: {total1}\nExpected: {expected_total1}"
    
    print(f"   MST edges: {mst1} PASS")
    print(f"   Total weight: {total1} PASS")

    # ----- Test 2: Single node -----
    print("\n--- Test 2: Single node (no edges) ---")
    n2 = 1
    edges2 = []
    mst2, total2 = kruskal_mst(n2, edges2)
    
    expected_mst2 = []
    expected_total2 = 0
    
    assert mst2 == expected_mst2, f"MST mismatch!\nGot: {mst2}\nExpected: {expected_mst2}"
    assert total2 == expected_total2, f"Total mismatch!\nGot: {total2}\nExpected: {expected_total2}"
    
    print(f"   MST edges: {mst2} ✅")
    print(f"   Total weight: {total2} ✅")

    # ----- Test 3: Two nodes, one edge -----
    print("\n--- Test 3: Two nodes, one edge ---")
    n3 = 2
    edges3 = [(5, 0, 1)]
    mst3, total3 = kruskal_mst(n3, edges3)
    
    expected_mst3 = [(0, 1, 5)]
    expected_total3 = 5
    
    assert mst3 == expected_mst3, f"MST mismatch!\nGot: {mst3}\nExpected: {expected_mst3}"
    assert total3 == expected_total3, f"Total mismatch!\nGot: {total3}\nExpected: {expected_total3}"
    
    print(f"   MST edges: {mst3} ✅")
    print(f"   Total weight: {total3} ✅")

    # ----- Test 4: Linear chain -----
    print("\n--- Test 4: Linear chain (3 nodes) ---")
    n4 = 3
    edges4 = [
        (1, 0, 1),
        (2, 1, 2),
    ]
    mst4, total4 = kruskal_mst(n4, edges4)
    
    expected_mst4 = [(0, 1, 1), (1, 2, 2)]
    expected_total4 = 3
    
    assert mst4 == expected_mst4, f"MST mismatch!\nGot: {mst4}\nExpected: {expected_mst4}"
    assert total4 == expected_total4, f"Total mismatch!\nGot: {total4}\nExpected: {expected_total4}"
    
    print(f"   MST edges: {mst4} ✅")
    print(f"   Total weight: {total4} ✅")

    # ----- Test 5: Complete graph (triangle) -----
    print("\n--- Test 5: Complete triangle graph ---")
    n5 = 3
    edges5 = [
        (1, 0, 1),
        (2, 1, 2),
        (3, 0, 2),
    ]
    mst5, total5 = kruskal_mst(n5, edges5)
    
    # Should pick edges with weights 1 and 2, skip edge with weight 3 (would create cycle)
    expected_mst5 = [(0, 1, 1), (1, 2, 2)]
    expected_total5 = 3
    
    assert mst5 == expected_mst5, f"MST mismatch!\nGot: {mst5}\nExpected: {expected_mst5}"
    assert total5 == expected_total5, f"Total mismatch!\nGot: {total5}\nExpected: {expected_total5}"
    
    print(f"   MST edges: {mst5} ✅")
    print(f"   Total weight: {total5} ✅")

    # ----- Test 6: All equal weights -----
    print("\n--- Test 6: All equal weights ---")
    n6 = 4
    edges6 = [
        (1, 0, 1),
        (1, 0, 2),
        (1, 0, 3),
        (1, 1, 2),
        (1, 1, 3),
        (1, 2, 3),
    ]
    mst6, total6 = kruskal_mst(n6, edges6)
    
    # Should pick any 3 edges, total weight = 3
    assert len(mst6) == 3, f"MST should have 3 edges, got {len(mst6)}"
    assert total6 == 3, f"Total mismatch!\nGot: {total6}\nExpected: 3"
    
    print(f"   MST edges: {mst6} ✅")
    print(f"   Total weight: {total6} ✅")

    # ----- Test 7: Larger graph (5 nodes) -----
    print("\n--- Test 7: Larger graph (5 nodes) ---")
    n7 = 5
    edges7 = [
        (1, 0, 1),
        (2, 0, 2),
        (3, 1, 2),
        (4, 1, 3),
        (5, 2, 3),
        (6, 2, 4),
        (7, 3, 4),
    ]
    mst7, total7 = kruskal_mst(n7, edges7)
    
    # Algorithm should pick: (0,1)=1, (0,2)=2, (1,3)=4, (2,4)=6
    # Total = 1+2+4+6 = 13
    expected_mst7 = [(0, 1, 1), (0, 2, 2), (1, 3, 4), (2, 4, 6)]
    expected_total7 = 13
    
    assert mst7 == expected_mst7, f"MST mismatch!\nGot: {mst7}\nExpected: {expected_mst7}"
    assert total7 == expected_total7, f"Total mismatch!\nGot: {total7}\nExpected: {expected_total7}"
    
    print(f"   MST edges: {mst7} ✅")
    print(f"   Total weight: {total7} ✅")

    # ----- Test 8: Disconnected graph (2 components) -----
    print("\n--- Test 8: Disconnected graph ---")
    n8 = 4
    edges8 = [
        (1, 0, 1),  # Component 1: nodes 0-1
        (2, 2, 3),  # Component 2: nodes 2-3
    ]
    mst8, total8 = kruskal_mst(n8, edges8)
    
    # Can only connect within components, not across
    # MST will have 2 edges (one per component), but won't connect all nodes
    expected_mst8 = [(0, 1, 1), (2, 3, 2)]
    expected_total8 = 3
    
    assert mst8 == expected_mst8, f"MST mismatch!\nGot: {mst8}\nExpected: {expected_mst8}"
    assert total8 == expected_total8, f"Total mismatch!\nGot: {total8}\nExpected: {expected_total8}"
    assert len(mst8) < n8 - 1, "Disconnected graph should have fewer than n-1 edges"
    
    print(f"   MST edges: {mst8} ✅")
    print(f"   Total weight: {total8} ✅")
    print(f"   Note: Only {len(mst8)} edges (disconnected graph)")

    # ----- Test 9: Larger weights -----
    print("\n--- Test 9: Large edge weights ---")
    n9 = 3
    edges9 = [
        (100, 0, 1),
        (200, 1, 2),
        (150, 0, 2),
    ]
    mst9, total9 = kruskal_mst(n9, edges9)
    
    # Pick (0,1)=100 and (0,2)=150, skip (1,2)=200
    expected_mst9 = [(0, 1, 100), (0, 2, 150)]
    expected_total9 = 250
    
    assert mst9 == expected_mst9, f"MST mismatch!\nGot: {mst9}\nExpected: {expected_mst9}"
    assert total9 == expected_total9, f"Total mismatch!\nGot: {total9}\nExpected: {expected_total9}"
    
    print(f"   MST edges: {mst9} ✅")
    print(f"   Total weight: {total9} ✅")

    # ----- Test 10: Star topology -----
    print("\n--- Test 10: Star topology (center node 0) ---")
    n10 = 5
    edges10 = [
        (1, 0, 1),
        (2, 0, 2),
        (3, 0, 3),
        (4, 0, 4),
        (10, 1, 2),  # Expensive edges between outer nodes
        (11, 2, 3),
        (12, 3, 4),
    ]
    mst10, total10 = kruskal_mst(n10, edges10)
    
    # Should pick all edges from center (0) to outer nodes
    expected_mst10 = [(0, 1, 1), (0, 2, 2), (0, 3, 3), (0, 4, 4)]
    expected_total10 = 10
    
    assert mst10 == expected_mst10, f"MST mismatch!\nGot: {mst10}\nExpected: {expected_mst10}"
    assert total10 == expected_total10, f"Total mismatch!\nGot: {total10}\nExpected: {expected_total10}"
    
    print(f"   MST edges: {mst10} ✅")
    print(f"   Total weight: {total10} ✅")

    print("\n" + "=" * 80)
    print("✅ All tests passed! (10/10)")
    print("=" * 80)

# Run comprehensive test suite
test_kruskal_mst()


####### dijkstra - a version easier understand ###################
def dijkstra_human(graph, start):
    """
    graph:
        {
            "A": [("B", 4), ("C", 1)],
            "B": [("D", 1)],
            "C": [("B", 2), ("D", 5)],
            "D": []
        }
    """

    # ---------- 1. Initialization ----------
    dist = {} # shortest distance from start to each node. Initialize to infinity, eventually updated to actual shortest distance.
    prev = {} # predecessor of each node in the path from start to that node.
    visited = {} # whether the shortest distance to that node is finalized.

    for node in graph:
        dist[node] = float("inf")
        prev[node] = None
        visited[node] = False

    dist[start] = 0

    # ---------- 2. Main logic ----------
    # Repeat until all nodes are finalized
    while True:

        # Step A: pick the closest unvisited node
        current = None
        current_dist = float("inf")

        for node in graph:
            if visited[node]:
                continue
            if dist[node] < current_dist: # Find the smallest distance
                current = node
                current_dist = dist[node]

        # No unvisited node left
        if current is None:
            break

        # Step B: lock current in because it has the smallest distance
        visited[current] = True

        # Step C: update current's neighbors in dist[]
        for neighbor, weight in graph[current]:
            if visited[neighbor]:
                continue

            new_dist = dist[current] + weight
            if new_dist < dist[neighbor]:
                dist[neighbor] = new_dist
                prev[neighbor] = current

    return dist, prev
def reconstruct_path(prev, start, end):
    path = []
    cur = end
    while cur is not None:
        path.append(cur)
        cur = prev[cur]
    path.reverse()
    return path if path and path[0] == start else []


def test_dijkstra_human():
    print("=" * 80)
    print("Testing dijkstra_human()")
    print("=" * 80)
    
    # ----- Test 1: Basic graph with multiple paths -----
    print("\n--- Test 1: Basic graph ---")
    graph1 = {
        "A": [("C", 1), ("B", 4)],
        "B": [("D", 1)],
        "C": [("B", 2), ("D", 5)],
        "D": []
    }

    # Expected shortest distances from A:
    # A -> A = 0
    # A -> C = 1
    # A -> B = A->C->B = 1+2 = 3 (better than A->B=4)
    # A -> D = A->C->B->D = 1+2+1 = 4 (better than A->C->D=6)
    expected_dist1 = {"A": 0, "B": 3, "C": 1, "D": 4}

    dist1, prev1 = dijkstra_human(graph1, "A")

    assert dist1 == expected_dist1, f"dist mismatch!\nGot: {dist1}\nExpected: {expected_dist1}"

    path1 = reconstruct_path(prev1, "A", "D")
    assert path1 == ["A", "C", "B", "D"], f"path mismatch!\nGot: {path1}\nExpected: ['A','C','B','D']"

    print(f"   distances: {dist1} ✅")
    print(f"   path A->D: {path1} ✅")

    # ----- Test 2: Single node -----
    print("\n--- Test 2: Single node ---")
    graph2 = {"X": []}
    expected_dist2 = {"X": 0}
    
    dist2, prev2 = dijkstra_human(graph2, "X")
    assert dist2 == expected_dist2, f"dist mismatch!\nGot: {dist2}\nExpected: {expected_dist2}"
    
    path2 = reconstruct_path(prev2, "X", "X")
    assert path2 == ["X"], f"path mismatch!\nGot: {path2}\nExpected: ['X']"
    
    print(f"   distances: {dist2} ✅")
    print(f"   path X->X: {path2} ✅")

    # ----- Test 3: Disconnected graph -----
    print("\n--- Test 3: Disconnected graph ---")
    graph3 = {
        "A": [("B", 1)],
        "B": [],
        "C": [("D", 1)],
        "D": []
    }
    expected_dist3 = {"A": 0, "B": 1, "C": float("inf"), "D": float("inf")}
    
    dist3, prev3 = dijkstra_human(graph3, "A")
    assert dist3 == expected_dist3, f"dist mismatch!\nGot: {dist3}\nExpected: {expected_dist3}"
    
    path3 = reconstruct_path(prev3, "A", "C")
    assert path3 == [], f"path mismatch!\nGot: {path3}\nExpected: []"
    
    print(f"   distances: {dist3} ✅")
    print(f"   path A->C (unreachable): {path3} ✅")

    # ----- Test 4: Linear chain -----
    print("\n--- Test 4: Linear chain ---")
    graph4 = {
        "A": [("B", 2)],
        "B": [("C", 3)],
        "C": [("D", 1)],
        "D": []
    }
    expected_dist4 = {"A": 0, "B": 2, "C": 5, "D": 6}
    
    dist4, prev4 = dijkstra_human(graph4, "A")
    assert dist4 == expected_dist4, f"dist mismatch!\nGot: {dist4}\nExpected: {expected_dist4}"
    
    path4 = reconstruct_path(prev4, "A", "D")
    assert path4 == ["A", "B", "C", "D"], f"path mismatch!\nGot: {path4}\nExpected: ['A','B','C','D']"
    
    print(f"   distances: {dist4} ✅")
    print(f"   path A->D: {path4} ✅")

    # ----- Test 5: Complex graph with tie-breaking -----
    print("\n--- Test 5: Complex graph with multiple shortest paths ---")
    graph5 = {
        "S": [("A", 1), ("B", 4)],
        "A": [("B", 2), ("C", 5)],
        "B": [("C", 1)],
        "C": [("T", 3)],
        "T": []
    }
    # S->A: 1
    # S->B: min(4, S->A->B=1+2=3) = 3
    # S->C: min(S->A->C=1+5=6, S->B->C=3+1=4) = 4
    # S->T: S->C->T = 4+3 = 7
    expected_dist5 = {"S": 0, "A": 1, "B": 3, "C": 4, "T": 7}
    
    dist5, prev5 = dijkstra_human(graph5, "S")
    assert dist5 == expected_dist5, f"dist mismatch!\nGot: {dist5}\nExpected: {expected_dist5}"
    
    path5 = reconstruct_path(prev5, "S", "T")
    assert path5 == ["S", "A", "B", "C", "T"], f"path mismatch!\nGot: {path5}\nExpected: ['S','A','B','C','T']"
    
    print(f"   distances: {dist5} ✅")
    print(f"   path S->T: {path5} ✅")

    # ----- Test 6: Graph with self-loops (should be ignored) -----
    print("\n--- Test 6: Triangle graph ---")
    graph6 = {
        "X": [("Y", 1), ("Z", 4)],
        "Y": [("Z", 2)],
        "Z": []
    }
    expected_dist6 = {"X": 0, "Y": 1, "Z": 3}
    
    dist6, prev6 = dijkstra_human(graph6, "X")
    assert dist6 == expected_dist6, f"dist mismatch!\nGot: {dist6}\nExpected: {expected_dist6}"
    
    path6 = reconstruct_path(prev6, "X", "Z")
    assert path6 == ["X", "Y", "Z"], f"path mismatch!\nGot: {path6}\nExpected: ['X','Y','Z']"
    
    print(f"   distances: {dist6} ✅")
    print(f"   path X->Z: {path6} ✅")

    # ----- Test 7: All equal weights -----
    print("\n--- Test 7: All equal weights ---")
    graph7 = {
        "A": [("B", 1), ("C", 1)],
        "B": [("D", 1)],
        "C": [("D", 1)],
        "D": []
    }
    expected_dist7 = {"A": 0, "B": 1, "C": 1, "D": 2}
    
    dist7, prev7 = dijkstra_human(graph7, "A")
    assert dist7 == expected_dist7, f"dist mismatch!\nGot: {dist7}\nExpected: {expected_dist7}"
    
    path7 = reconstruct_path(prev7, "A", "D")
    # Either A->B->D or A->C->D is valid (both length 2)
    assert len(path7) == 3 and path7[0] == "A" and path7[2] == "D", f"path invalid!\nGot: {path7}"
    
    print(f"   distances: {dist7} ✅")
    print(f"   path A->D: {path7} ✅")

    # ----- Test 8: Large weights -----
    print("\n--- Test 8: Large weights ---")
    graph8 = {
        "A": [("B", 100), ("C", 10)],
        "B": [],
        "C": [("B", 50)]
    }
    expected_dist8 = {"A": 0, "B": 60, "C": 10}
    
    dist8, prev8 = dijkstra_human(graph8, "A")
    assert dist8 == expected_dist8, f"dist mismatch!\nGot: {dist8}\nExpected: {expected_dist8}"
    
    path8 = reconstruct_path(prev8, "A", "B")
    assert path8 == ["A", "C", "B"], f"path mismatch!\nGot: {path8}\nExpected: ['A','C','B']"
    
    print(f"   distances: {dist8} ✅")
    print(f"   path A->B: {path8} ✅")

    print("\n" + "=" * 80)
    print("✅ All tests passed! (8/8)")
    print("=" * 80)


# Run the comprehensive test suite
test_dijkstra_human()
