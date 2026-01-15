# Given a sorted array of positive integers and a target value, count the number # of pairs (i, j) where i < j and array[i] + array[j] <= target.
# Example  Input:
# prices = [1, 2, 3, 4, 5]
# budget = 7
# Output: 8
def countAffordablePairs(prices, budget):
    # Write your code here
    result = 0
    for i, m in enumerate(prices):
        r = budget - m
        for j, n in enumerate(prices[i+1:]):
            if n <=r:
                result +=1
    return result
# Write a function "deleteDuplicates" that removes consecutive duplicate nodes # in-place, retaining only the first node of each code. Return the head of the # resulting list.
# Example   Input
# head = [1, 2, 2, 2, 3, 4, 4, 5]
# Output [1, 2, 3, 4, 5]
# The function is expected to return an INTEGER_SINGLY_LINKED_LIST.
# The function accepts INTEGER_SINGLY_LINKED_LIST head as parameter.
# For your reference:
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
class SinglyLinkedListNode:
    def __init__(self, data, next=None):
        self.data = data
        self.next = next
def deleteDuplicates(head: SinglyLinkedListNode) -> SinglyLinkedListNode:
    # Write your code here
    if not head:
        return head
    fast = head.next
    slow = head
    while fast:
        if fast.data == slow.data:
            slow.next = fast.next
            fast = fast.next
            continue
        slow = fast
        fast = fast.next
    return head
# Given n, return all valid sequences of n pairs of '<' and '>' with proper  nesting.
# Examples   Example 1
# Input: n = 1
# Output: <>
# The function is expected to return a STRING_ARRAY.
# The function accepts INTEGER n as parameter.
def generateAngleBracketSequences(n):
    # Write your code here
    result = []    
    def backtrack(current, open_count, close_count):
        """
        Generate valid angle bracket sequences using backtracking.        
        Args:
            current: Current sequence being built
            open_count: Number of '<' brackets used so far
            close_count: Number of '>' brackets used so far
        """
        # Base case: we've used all n pairs
        if open_count == n and close_count == n:
            result.append(current)
            return
        
        # Add '<' if we haven't used all n opening brackets
        if open_count < n:
            backtrack(current + '<', open_count + 1, close_count)
        
        # Add '>' only if we have more opening brackets than closing ones
        # This ensures proper nesting
        if close_count < open_count:
            backtrack(current + '>', open_count, close_count + 1)
    
    backtrack('', 0, 0)
    return result
# Given a non-decreasing array of integers and an integer K, remove in-place any element that is within K of the previous kept element and return the new 
# # length. Use constant extra space and single pass with two pointers.
# Example  Input:
# timestamps = [1, 2, 3, 8, 10]
# K = 3
# Output:  2
# Explanation:
#    We start by keeping the first timestamp 1.
#    Next, 2 − 1 = 1 < 3, so 2 is removed.
#    Next, 3 − 1 = 2 < 3, so 3 is removed.
#    Next, 8 − 1 = 7 ≥ 3, so we keep 8.
#    Finally, 10 − 8 = 2 < 3, so 10 is removed.
# The remaining timestamps are [1, 8], so the new length is 2.
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY timestamps
#  2. INTEGER K
def debounceTimestamps(timestamps, K):
    # Write your code here
    if not timestamps:
        return len(timestamps)
    p = 0
    i = 1
    while i < len(timestamps):
        if timestamps[i] >= (timestamps[p] + K):
            p = i
            i+=1
            continue
        timestamps.pop(i)
    return len(timestamps)
# Given an array of positive integers and a target integer, return the indices of # two elements that sum to the target or [-1, -1] if no such pair exists.
# Example 1  Input:
# taskDurations = [2, 7, 11, 15]
# slotLength = 9
# Output: 0, 1
# The function is expected to return an INTEGER_ARRAY.
# The function accepts following parameters:
#  1. INTEGER_ARRAY taskDurations
#  2. INTEGER slotLength
def findTaskPairForSlot(taskDurations, slotLength):
    # Write your code here
    if not taskDurations or len(taskDurations) < 2:
        return -1, -1
    for i, m in enumerate(taskDurations):
        for j, n in enumerate(taskDurations[i + 1:]):
            if (m + n) != slotLength:
                continue
            else:
                return i, i + 1 + j
    return -1,-1
def findTaskPairForSlotUsingDict(taskDurations, slotLength):
    # Write your code here
    seen = {}
    for i, x in enumerate(taskDurations):
        need = slotLength - x
        if need in seen:
            return [seen[need], i]
        # store earliest index for x
        if x not in seen:
            seen[x] = i
    return [-1, -1]
# Given two strings s and t, return 1 if t is an anagram of s, otherwise return 0.
# Example 1  Input:
# s = listen
# t = silent
# Output:  1
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. STRING s
#  2. STRING t
def isAnagram(s, t):
    # Write your code here
    if not s or not t:
        return 0
    if len(s) != len(t):
        return 0
    d = {}
    for c in s:
        if c not in d.keys():
            d[c] = 1
        else:
            d[c] = d[c] + 1
    for ct in t:
        if ct not in d.keys():
            return 0
        else:
            d[ct] = d[ct] -1
    for v in d.values():
        if v != 0:
            return 0            
    return 1
# Given a string of digits where '2'-'9' map to letters (like on a phone keypad) # and '0','1' map to themselves, return all possible letter combinations in # lexicographical order.
# Examples    Input:  digits = 23
# Output:  ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']
# Explanation:
# Step 1: Map '2' → [a, b, c], '3' → [d, e, f].
# Step 2: Use backtracking: fix first letter then append each letter from the # second set.
# For 'a': combine with [d, e, f] → [ad, ae, af]
# For 'b': combine with [d, e, f] → [bd, be, bf]
# For 'c': combine with [d, e, f] → [cd, ce, cf]
# Step 3: Collect all combinations and sort lexicographically (they are already # in order).
# Complete the 'minTasksToCancelForNoConflict' function below.
# The function is expected to return a STRING_ARRAY.
# The function accepts STRING digits as parameter.
def minTasksToCancelForNoConflict(digits):
    # Map digits to letters (phone keypad)
    digit_map = {
        '2': ['a', 'b', 'c'],
        '3': ['d', 'e', 'f'],
        '4': ['g', 'h', 'i'],
        '5': ['j', 'k', 'l'],
        '6': ['m', 'n', 'o'],
        '7': ['p', 'q', 'r', 's'],
        '8': ['t', 'u', 'v'],
        '9': ['w', 'x', 'y', 'z'],
        '0': ['0'],
        '1': ['1']
    }
    
    if not digits:
        return []
    
    result = ['']
    
    # For each digit in the input, combine with all existing results
    for digit in digits:
        if digit not in digit_map:
            continue
        temp = []
        for existing in result:
            for letter in digit_map[digit]:
                temp.append(existing + letter)
        result = temp
    
    return sorted(result)
# Given an NxN grid where 0 is empty and 1 is blocked, return true if N cameras # can be placed on empty cells such that no two share the same row, column, or # diagonal.
# Example 1
# Input:
# N = 4
# grid = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
# Output: True
# Explanation:
# We need to place 4 cameras so that no two share a row, column, or diagonal. One # valid arrangement is:
# Row 0 → column 1
# Row 1 → column 3
# Row 2 → column 0
# Row 3 → column 2
# Each row has exactly one camera, no two are in the same column, and no two lie on the same diagonal. Thus the function returns true.
# The function is expected to return a BOOLEAN.
# The function accepts following parameters:
#  1. INTEGER N
#  2. 2D_INTEGER_ARRAY grid
def canPlaceSecurityCameras(N, grid):
    """
    Check if N cameras can be placed on an NxN grid such that no two cameras
    share the same row, column, or diagonal.
    Uses backtracking to try placing one camera per row.
    """
    # Track which columns are occupied
    cols = set()
    # Track which diagonals are occupied (row - col)
    diag1 = set()
    # Track which anti-diagonals are occupied (row + col)
    diag2 = set()
    
    def backtrack(row):
        # Base case: we've placed N cameras (one per row)
        if row == N:
            return True
        
        # Try placing a camera in each column of current row
        for col in range(N):
            # Check if cell is empty and no conflicts
            if grid[row][col] == 0 and col not in cols and \
               (row - col) not in diag1 and (row + col) not in diag2:
                # Place camera
                cols.add(col)
                diag1.add(row - col)
                diag2.add(row + col)
                
                # Try to place remaining cameras
                if backtrack(row + 1):
                    return True
                
                # Backtrack if placement didn't lead to solution
                cols.remove(col)
                diag1.remove(row - col)
                diag2.remove(row + col)
        
        return False
    
    return backtrack(0)
# Given n computers labeled 0 to n-1 and a list of bidirectional communication # links, find the number of connected components.
# Example: Input:
# n = 4
# links = [[0, 1], [2, 3]]
# Output: 2
# Explanation: There are 4 computers: 0, 1, 2, and 3. Links connect 0-1 and 2-3. # Computers 0 and 1 form one group since they are directly connectable. # Similarly, 2 and 3 form another group. There are no connections between the two # groups, so the number of isolated communication groups is 2.
# Constraints: 
# 1 <= n <= 1000
# 0 <= links.length <= n * (n - 1) / 2
# links[i].length == 2 for each valid i
# 0 <= links[i][0] < n
# 0 <= links[i][1] < n
# links[i][0] != links[i][1] for each valid i (No self-loops)
# Each pair [a, b] is bidirectional, i.e., [a, b] and [b, a] are considered the # same link
# No duplicate links (i.e., no repeated [a, b] or [b, a]) in links
# All values in each link are integers
# # The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. 2D_INTEGER_ARRAY links
#  2. INTEGER n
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

# Given n (0-based indexing), return the n-th Fibonacci number where F(0) = 1, F# (1) = 2, and F(n) = F(n-1) + F(n-2).
# Example: Input: n = 3
# Output: 5
# Explanation:
# Compute intervals step by step: interval[0] = 1, interval[1] = 2. Then interval[2] = 1 + 2 = 3, interval[3] = 2 + 3 = 5. So for n = 3, the function returns 5.
# The function is expected to return a LONG_INTEGER.
# The function accepts INTEGER n as parameter.
def getAutoSaveInterval(n):
    # Write your code here
    def backtrack(i):
        if i == 1:
            return 2
        if i == 0:
            return 1
        i = backtrack(i - 1) + backtrack(i - 2)
        return i        
    result = backtrack(n)
    return result    
def getAutoSaveIntervalUsingLoop(n):
    # Write your code here
    if n == 0:
        return 1
    if n == 1:
        return 2
    i = 1
    j = 2
    for x in range(2, n + 1):
        result = i + j
        i = j
        j = result        
    return result

# Given the root of a binary search tree, return the height of the tree. Height # is the number of nodes along the longest path from root to leaf.
# Example Input: n = 7
# values = [4, 2, 6, 1, 3, 5, 7]
# leftChild = [1, 3, 5, -1, -1, -1, -1]
# rightChild = [2, 4, 6, -1, -1, -1, -1]
# Output: 3

# Input Format: 
# 
# The first line contains n: integer denoting number of nodes in the binary # search tree.
# The next n lines contains individual elements of the array. values[i] is the # integer value stored in the iᵗʰ node.
# The next line contains an integer m denoting length of leftChild.
# The next m lines contains the elements of leftChild. leftChild[i] is the index # of the left child of node i, or -1 if none.
# The next line contains an integer p denoting length of rightChild.
# The next p lines contains the elements of rightChild. rightChild[i] is the # index of the right child of node i, or -1 if none.
# Constraints
# 
# 0 <= n <= 1000
# values.length == n
# leftChild.length == n
# rightChild.length == n
# For all 0 <= i < n: -10^9 <= values[i] <= 10^9
# All values[i] are unique
# For all 0 <= i < n: leftChild[i] == -1 or (0 <= leftChild[i] < n)
# For all 0 <= i < n: rightChild[i] == -1 or (0 <= rightChild[i] < n)
# For all 0 <= i < n: if leftChild[i] != -1 then values[leftChild[i]] < values[i]
# For all 0 <= i < n: if rightChild[i] != -1 then values[rightChild[i]] > values# [i]
# The set of edges defined by (i, leftChild[i]) and (i, rightChild[i]) forms a # single connected acyclic graph (a tree)
# Output Format: 
# 
# Return a single integer representing the height of the tree: the number of # nodes along the longest path from the root to any leaf. If n = 0, return 0.
# Sample Input 0
# 
# 1
# 10
# 1
# -1
# 1
# -1
# Sample Output 0
# 
# 1
# Sample Input 1
# 
# 2
# 5
# 3
# 2
# 1
# -1
# 2
# -1
# -1
# Sample Output 1
# 
# 2
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY values
#  2. INTEGER_ARRAY leftChild
#  3. INTEGER_ARRAY rightChild
#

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
# Compare BSTs for Equal Values but Different Structure
# Given two binary search trees root1 and root2, return true if they contain the # same multiset of values but have different structures, otherwise return false. 
# Example:  
# Input: 
# root1 = [4, 2, 5, 1, 3, 100001, 100001]
# root2 = [3, 1, 5, 100001, 2, 4, 100001]
# Output:  true
# Constraints: 
# 0 <= root1.length <= 1000
# 0 <= root2.length <= 1000
# BST property holds: for every node, all values in its left subtree <= node.# value <= all values in its right subtree
# Trees may contain duplicate values
#
# The function is expected to return a BOOLEAN.
# The function accepts following parameters:
#  1. INTEGER_ARRAY root1
#  2. INTEGER_ARRAY root2
def verifySameMultisetDifferentStructure(root1, root2):
    """
    Check if two BSTs contain the same multiset of values but have different structures.
    
    In array-based BST representation:
    - Index 0 is root
    - For node at index i: left child at 2*i+1, right child at 2*i+2
    - Value 100001 or None represents null nodes
    
    Args:
        root1: List representing first BST in array format (level-order)
        root2: List representing second BST in array format (level-order)
    
    Returns:
        True if same multiset but different structure, False otherwise
    """
    NULL_VALUE = 100001  # Special marker for null nodes
    
    def get_multiset(root):
        """Extract all valid (non-null) values from tree array and sort them."""
        if not root:
            return []
        return sorted([val for val in root if val is not None and val != NULL_VALUE])
    
    def get_structure_signature(root):
        """
        Create a signature representing the tree structure.
        Uses level-order traversal to capture the tree shape.
        """
        if not root:
            return ""
        
        # Build structure signature using level-order positions
        # 'N' for null, 'V' for valid node
        signature = []
        for val in root:
            if val is None or val == NULL_VALUE:
                signature.append('N')
            else:
                signature.append('V')
        
        # Remove trailing nulls (they don't affect structure)
        while signature and signature[-1] == 'N':
            signature.pop()
        
        return ''.join(signature)
    
    # Get multisets from both trees
    multiset1 = get_multiset(root1)
    multiset2 = get_multiset(root2)
    
    # Must have same multiset of values
    if multiset1 != multiset2:
        return False
    
    # Empty or single node - no structure variation possible
    if len(multiset1) <= 1:
        return False
    
    # Compare structure signatures
    sig1 = get_structure_signature(root1)
    sig2 = get_structure_signature(root2)
    
    # Return True if same values but different structures
    return sig1 != sig2

# Given an array of integers and a positive integer k, find the length of the # longest arithmetic progression with common difference k. Ignore duplicates.
# Example: Input:
# arr = [8, 1, -1, 0, 3, 6, 2, 4, 5, 7, 9]
# k = 2
# Output: 6
# Explanation: The longest arithmetic progression with difference 2 is:
# -1, 1, 3, 5, 7, 9 (length = 6)
# The function is expected to return an INTEGER.
# The function accepts following parameters:
#  1. INTEGER_ARRAY arr
#  2. INTEGER k
def findLongestArithmeticProgression(arr, k):
    """
    Find the length of the longest arithmetic progression with common difference k.    
    An arithmetic progression is a sequence where consecutive elements differ by k.
    For example, with k=2: [1, 3, 5, 7, 9] or [-1, 1, 3, 5]    
    Args:
        arr: List of integers (may contain duplicates)
        k: Common difference for the arithmetic progression    
    Returns:
        Length of the longest arithmetic progression with difference k
    
    Time Complexity: O(n)
    Space Complexity: O(n)
    """
    if not arr or k <= 0:
        return 0
    
    # Remove duplicates by converting to set
    unique_values = set(arr)
    
    # Track which values we've already used as starting points
    visited = set()
    max_length = 0
    
    for num in unique_values:
        # Skip if we've already counted this as part of a sequence
        if num in visited:
            continue
        
        # Check if this could be the start of a sequence
        # (i.e., num - k is not in the set)
        if num - k not in unique_values:
            # This is a potential start of a sequence
            current = num
            length = 0
            
            # Count forward along the arithmetic progression
            while current in unique_values:
                visited.add(current)
                length += 1
                current += k
            
            max_length = max(max_length, length)
    
    return max_length