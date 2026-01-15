#!/usr/bin/env python3
"""
Test suite for hackerRank11-20.py
Contains comprehensive tests for all 11 functions implemented in hackerRank11-20.py
"""

import sys
sys.path.insert(0, '.')

# Import from hackerRank11-20.py
import importlib.util
spec = importlib.util.spec_from_file_location("hackerRank11_20", "hackerRank11-20.py")
hackerRank11_20 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hackerRank11_20)

countAffordablePairs = hackerRank11_20.countAffordablePairs
SinglyLinkedListNode = hackerRank11_20.SinglyLinkedListNode
deleteDuplicates = hackerRank11_20.deleteDuplicates
generateAngleBracketSequences = hackerRank11_20.generateAngleBracketSequences
debounceTimestamps = hackerRank11_20.debounceTimestamps
findTaskPairForSlot = hackerRank11_20.findTaskPairForSlot
isAnagram = hackerRank11_20.isAnagram
minTasksToCancelForNoConflict = hackerRank11_20.minTasksToCancelForNoConflict
canPlaceSecurityCameras = hackerRank11_20.canPlaceSecurityCameras
countIsolatedCommunicationGroups = hackerRank11_20.countIsolatedCommunicationGroups
getAutoSaveInterval = hackerRank11_20.getAutoSaveInterval
getAutoSaveIntervalUsingLoop = hackerRank11_20.getAutoSaveIntervalUsingLoop
getBinarySearchTreeHeight = hackerRank11_20.getBinarySearchTreeHeight
verifySameMultisetDifferentStructure = hackerRank11_20.verifySameMultisetDifferentStructure
findLongestArithmeticProgression = hackerRank11_20.findLongestArithmeticProgression


def createSinglyList(values):
    """Helper function to create a singly linked list from a list of values."""
    head = SinglyLinkedListNode(values[0])
    for val in values[1:]:
        node = SinglyLinkedListNode(val, None)
        curr = head
        while curr.next:
            curr = curr.next
        curr.next = node
    return head


def linkedListToList(head):
    """Helper function to convert a singly linked list to a Python list."""
    result = []
    current = head
    while current:
        result.append(current.data)
        current = current.next
    return result


if __name__ == "__main__":
    print("=" * 80)
    print("HACKERRANK 11-20 TEST SUITE")
    print("=" * 80)
    
    # Test 1: countAffordablePairs
    print("\n1. countAffordablePairs tests:")
    print("-" * 80)
    prices = [1, 2, 3, 4, 5]
    budget = 7
    result = countAffordablePairs(prices, budget)
    print(f"   Input: prices={prices}, budget={budget}")
    print(f"   Result: {result}, expected=8 {'PASS' if result == 8 else 'FAIL'}")
    
    # Test 2: deleteDuplicates
    print("\n2. deleteDuplicates tests:")
    print("-" * 80)
    head = createSinglyList([1, 2, 2, 2, 3, 4, 4, 5])
    result = deleteDuplicates(head)
    result_list = linkedListToList(result)
    print(f"   Input: [1, 2, 2, 2, 3, 4, 4, 5]")
    print(f"   Result: {result_list}, expected=[1, 2, 3, 4, 5] {'PASS' if result_list == [1, 2, 3, 4, 5] else 'FAIL'}")
    
    # Test 3: generateAngleBracketSequences
    print("\n3. generateAngleBracketSequences tests:")
    print("-" * 80)
    for n in [1, 2, 3]:
        result = generateAngleBracketSequences(n)
        print(f"   n={n}: {result}")
    
    # Test 4: debounceTimestamps
    print("\n4. debounceTimestamps tests:")
    print("-" * 80)
    # Test 1: Basic example [1, 2, 3, 8, 10], K=3 -> [1, 8], length=2
    test1 = [1, 2, 3, 8, 10]
    result1 = debounceTimestamps(test1, 3)
    print(f"   Test 1 - Input: [1, 2, 3, 8, 10], K=3")
    print(f"            Result: {test1}, length={result1}, expected=[1, 8], length=2 {'PASS' if test1 == [1, 8] else 'FAIL'}")
    
    # Test 2: All within range [1, 2, 3, 4], K=10 -> [1], length=1
    test2 = [1, 2, 3, 4]
    result2 = debounceTimestamps(test2, 10)
    print(f"   Test 2 - Input: [1, 2, 3, 4], K=10")
    print(f"            Result: {test2}, length={result2}, expected=[1], length=1 {'PASS' if test2 == [1] else 'FAIL'}")
    
    # Test 5: findTaskPairForSlot
    print("\n5. findTaskPairForSlot tests:")
    print("-" * 80)
    # Test 1: Basic case [2, 7, 11, 15], target=9 -> (0, 1) since 2+7=9
    result1 = findTaskPairForSlot([2, 7, 11, 15], 9)
    print(f"   Test 1 - [2, 7, 11, 15], target=9: {result1}, expected=(0, 1) {'PASS' if result1 == (0, 1) else 'FAIL'}")
    
    # Test 2: No pair found [1, 2, 3], target=10 -> (-1, -1)
    result2 = findTaskPairForSlot([1, 2, 3], 10)
    print(f"   Test 2 - [1, 2, 3], target=10: {result2}, expected=(-1, -1) {'PASS' if result2 == (-1, -1) else 'FAIL'}")
    
    # Test 6: isAnagram
    print("\n6. isAnagram tests:")
    print("-" * 80)
    result = isAnagram('listen', 'silent')
    print(f"   Input: s='listen', t='silent'")
    print(f"   Result: {result}, expected=1 {'PASS' if result == 1 else 'FAIL'}")
    
    # Test 7: minTasksToCancelForNoConflict (Letter Combinations)
    print("\n7. minTasksToCancelForNoConflict (Letter Combinations) tests:")
    print("-" * 80)
    # Test 1: Single digit
    result1 = minTasksToCancelForNoConflict('2')
    print(f"   Test 1 - digits='2': {result1}")
    print(f"            expected=['a', 'b', 'c'] {'PASS' if result1 == ['a', 'b', 'c'] else 'FAIL'}")
    
    # Test 2: Two digits
    result2 = minTasksToCancelForNoConflict('23')
    expected2 = ['ad', 'ae', 'af', 'bd', 'be', 'bf', 'cd', 'ce', 'cf']
    print(f"   Test 2 - digits='23': {result2}")
    print(f"            expected={expected2} {'PASS' if result2 == expected2 else 'FAIL'}")
    
    # Test 8: canPlaceSecurityCameras (N-Queens variant)
    print("\n8. canPlaceSecurityCameras (N-Queens variant) tests:")
    print("-" * 80)
    # Test 1: 4x4 empty grid - should be True
    grid1 = [[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
    result1 = canPlaceSecurityCameras(4, grid1)
    print(f"   Test 1 - 4x4 empty grid: {result1}, expected=True {'PASS' if result1 == True else 'FAIL'}")
    
    # Test 2: 2x2 empty grid
    grid2 = [[0, 0], [0, 0]]
    result2 = canPlaceSecurityCameras(2, grid2)
    print(f"   Test 2 - 2x2 empty grid: {result2}, expected=True {'PASS' if result2 == True else 'FAIL'}")
    
    # Test 3: 1x1 empty grid
    grid3 = [[0]]
    result3 = canPlaceSecurityCameras(1, grid3)
    print(f"   Test 3 - 1x1 empty grid: {result3}, expected=True {'PASS' if result3 == True else 'FAIL'}")
    
    # Test 4: 3x3 empty grid
    grid4 = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
    result4 = canPlaceSecurityCameras(3, grid4)
    print(f"   Test 4 - 3x3 empty grid: {result4}, expected=True {'PASS' if result4 == True else 'FAIL'}")
    
    # Test 5: 4x4 grid with some blocked cells
    grid5 = [[0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1], [1, 0, 0, 0]]
    result5 = canPlaceSecurityCameras(4, grid5)
    print(f"   Test 5 - 4x4 grid with obstacles: {result5}")
    
    # Test 6: 2x2 grid where cameras can't be placed
    grid6 = [[1, 0], [0, 1]]
    result6 = canPlaceSecurityCameras(2, grid6)
    print(f"   Test 6 - 2x2 grid with diagonal blocks: {result6}")
    
    # Test 7: 5x5 empty grid
    grid7 = [[0]*5 for _ in range(5)]
    result7 = canPlaceSecurityCameras(5, grid7)
    print(f"   Test 7 - 5x5 empty grid: {result7}, expected=True {'PASS' if result7 == True else 'FAIL'}")
    
    # Test 9: countIsolatedCommunicationGroups
    print("\n9. countIsolatedCommunicationGroups tests:")
    print("-" * 80)
    # Test 1: Basic - two separate groups [0,1] and [2,3]
    result1 = countIsolatedCommunicationGroups([[0, 1], [2, 3]], 4)
    print(f"   Test 1 - [[0,1], [2,3]], n=4: {result1}, expected=2 {'PASS' if result1 == 2 else 'FAIL'}")
    
    # Test 2: No links - all isolated
    result2 = countIsolatedCommunicationGroups([], 4)
    print(f"   Test 2 - [], n=4: {result2}, expected=4 {'PASS' if result2 == 4 else 'FAIL'}")
    
    # Test 3: All connected - one component
    result3 = countIsolatedCommunicationGroups([[0, 1], [1, 2], [2, 3]], 4)
    print(f"   Test 3 - [[0,1], [1,2], [2,3]], n=4: {result3}, expected=1 {'PASS' if result3 == 1 else 'FAIL'}")
    
    # Test 4: Single node
    result4 = countIsolatedCommunicationGroups([], 1)
    print(f"   Test 4 - [], n=1: {result4}, expected=1 {'PASS' if result4 == 1 else 'FAIL'}")
    
    # Test 5: Three groups with complex links
    result5 = countIsolatedCommunicationGroups([[0, 1], [1, 2], [4, 5]], 6)
    print(f"   Test 5 - [[0,1], [1,2], [4,5]], n=6: {result5}, expected=3 {'PASS' if result5 == 3 else 'FAIL'}")
    
    # Test 6: Cyclic connections
    result6 = countIsolatedCommunicationGroups([[0, 1], [1, 2], [2, 0]], 3)
    print(f"   Test 6 - [[0,1], [1,2], [2,0]], n=3: {result6}, expected=1 {'PASS' if result6 == 1 else 'FAIL'}")
    
    # Test 7: Large isolated groups
    result7 = countIsolatedCommunicationGroups([[0, 1], [2, 3], [4, 5], [6, 7]], 8)
    print(f"   Test 7 - Multiple pairs, n=8: {result7}, expected=4 {'PASS' if result7 == 4 else 'FAIL'}")
    
    # Test 10: getAutoSaveInterval
    print("\n10. getAutoSaveInterval tests:")
    print("-" * 80)
    for n in [0, 1, 2, 3, 4]:
        result_recursive = getAutoSaveInterval(n)
        result_loop = getAutoSaveIntervalUsingLoop(n)
        print(f"   n={n}: Recursive={result_recursive}, Loop={result_loop}")
    
    # Test 11: getBinarySearchTreeHeight
    print("\n11. getBinarySearchTreeHeight tests:")
    print("-" * 80)
    
    # Test 1: Single node tree
    values1 = [10]
    leftChild1 = [-1]
    rightChild1 = [-1]
    result1 = getBinarySearchTreeHeight(values1, leftChild1, rightChild1)
    print(f"   Test 1 - Single node: {result1}, expected=1 {'PASS' if result1 == 1 else 'FAIL'}")
    
    # Test 2: Two-node tree (root and left child)
    values2 = [5, 3]
    leftChild2 = [1, -1]
    rightChild2 = [-1, -1]
    result2 = getBinarySearchTreeHeight(values2, leftChild2, rightChild2)
    print(f"   Test 2 - Root with left child: {result2}, expected=2 {'PASS' if result2 == 2 else 'FAIL'}")
    
    # Test 3: Balanced tree (7 nodes)
    values3 = [4, 2, 6, 1, 3, 5, 7]
    leftChild3 = [1, 3, 5, -1, -1, -1, -1]
    rightChild3 = [2, 4, 6, -1, -1, -1, -1]
    result3 = getBinarySearchTreeHeight(values3, leftChild3, rightChild3)
    print(f"   Test 3 - Balanced tree (7 nodes): {result3}, expected=3 {'PASS' if result3 == 3 else 'FAIL'}")
    
    # Test 4: Empty tree
    values4 = []
    leftChild4 = []
    rightChild4 = []
    result4 = getBinarySearchTreeHeight(values4, leftChild4, rightChild4)
    print(f"   Test 4 - Empty tree: {result4}, expected=0 {'PASS' if result4 == 0 else 'FAIL'}")
    
    # Test 5: Skewed tree (all right children)
    values5 = [1, 2, 3, 4]
    leftChild5 = [-1, -1, -1, -1]
    rightChild5 = [1, 2, 3, -1]
    result5 = getBinarySearchTreeHeight(values5, leftChild5, rightChild5)
    print(f"   Test 5 - Skewed right tree (4 nodes): {result5}, expected=4 {'PASS' if result5 == 4 else 'FAIL'}")
    
    # Test 6: Skewed tree (all left children)
    values6 = [4, 3, 2, 1]
    leftChild6 = [1, 2, 3, -1]
    rightChild6 = [-1, -1, -1, -1]
    result6 = getBinarySearchTreeHeight(values6, leftChild6, rightChild6)
    print(f"   Test 6 - Skewed left tree (4 nodes): {result6}, expected=4 {'PASS' if result6 == 4 else 'FAIL'}")
    
    # Test 12: verifySameMultisetDifferentStructure
    print("\n12. verifySameMultisetDifferentStructure tests:")
    print("-" * 80)
    
    NULL = 100001  # Null marker used in the problem
    
    # Test 1: Example from problem - same values, different structures
    root1_1 = [4, 2, 5, 1, 3, NULL, NULL]
    root2_1 = [3, 1, 5, NULL, 2, 4, NULL]
    result1 = verifySameMultisetDifferentStructure(root1_1, root2_1)
    print(f"   Test 1 - Problem example (different structures): {result1}, expected=True {'PASS' if result1 else 'FAIL'}")
    
    # Test 2: Same values, same structure (identical trees)
    root1_2 = [4, 2, 5, 1, 3, NULL, NULL]
    root2_2 = [4, 2, 5, 1, 3, NULL, NULL]
    result2 = verifySameMultisetDifferentStructure(root1_2, root2_2)
    print(f"   Test 2 - Identical trees: {result2}, expected=False {'PASS' if not result2 else 'FAIL'}")
    
    # Test 3: Different multisets
    root1_3 = [4, 2, 5, 1, 3]
    root2_3 = [1, 2, 3, 4, 6]
    result3 = verifySameMultisetDifferentStructure(root1_3, root2_3)
    print(f"   Test 3 - Different multisets: {result3}, expected=False {'PASS' if not result3 else 'FAIL'}")
    
    # Test 4: Both empty
    root1_4 = []
    root2_4 = []
    result4 = verifySameMultisetDifferentStructure(root1_4, root2_4)
    print(f"   Test 4 - Both empty: {result4}, expected=False {'PASS' if not result4 else 'FAIL'}")
    
    # Test 5: Single node same value
    root1_5 = [5]
    root2_5 = [5]
    result5 = verifySameMultisetDifferentStructure(root1_5, root2_5)
    print(f"   Test 5 - Single node same: {result5}, expected=False {'PASS' if not result5 else 'FAIL'}")
    
    # Test 6: Two nodes, same values, different structures
    root1_6 = [2, 1, NULL]  # Root with left child
    root2_6 = [2, NULL, 1]  # Root with right child
    result6 = verifySameMultisetDifferentStructure(root1_6, root2_6)
    print(f"   Test 6 - Two nodes, different structure: {result6}, expected=True {'PASS' if result6 else 'FAIL'}")
    
    # Test 7: Same values with None instead of NULL marker
    root1_7 = [4, 2, 6, 1, 3, 5, 7, None]
    root2_7 = [3, 1, 5, None, 2, 4, 6, 7]
    result7 = verifySameMultisetDifferentStructure(root1_7, root2_7)
    print(f"   Test 7 - Same values, None padding: {result7}, expected=True {'PASS' if result7 else 'FAIL'}")
    
    # Test 8: Complete binary tree vs skewed tree
    root1_8 = [3, 2, 4, 1]  # Complete tree
    root2_8 = [1, NULL, 2, NULL, NULL, NULL, 3, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 4]  # Right-skewed
    result8 = verifySameMultisetDifferentStructure(root1_8, root2_8)
    print(f"   Test 8 - Complete vs skewed: {result8}, expected=True {'PASS' if result8 else 'FAIL'}")
    
    # Test 9: Three nodes, different structures
    root1_9 = [2, 1, 3]  # Balanced: 2 with children 1 and 3
    root2_9 = [1, NULL, 2, NULL, NULL, NULL, 3]  # Right chain: 1->2->3
    result9 = verifySameMultisetDifferentStructure(root1_9, root2_9)
    print(f"   Test 9 - Balanced vs right chain (3 nodes): {result9}, expected=True {'PASS' if result9 else 'FAIL'}")
    
    # Test 10: Three nodes, left chain vs right chain
    root1_10 = [3, 2, NULL, 1]  # Left chain: 3->2->1
    root2_10 = [1, NULL, 2, NULL, NULL, NULL, 3]  # Right chain: 1->2->3
    result10 = verifySameMultisetDifferentStructure(root1_10, root2_10)
    print(f"   Test 10 - Left chain vs right chain: {result10}, expected=True {'PASS' if result10 else 'FAIL'}")
    
    # Test 11: Larger tree with duplicates - same structure
    root1_11 = [5, 3, 7, 2, 4, 6, 8, 1]
    root2_11 = [5, 3, 7, 2, 4, 6, 8, 1]
    result11 = verifySameMultisetDifferentStructure(root1_11, root2_11)
    print(f"   Test 11 - Large identical trees: {result11}, expected=False {'PASS' if not result11 else 'FAIL'}")
    
    # Test 12: Larger tree - different structures
    root1_12 = [4, 2, 6, 1, 3, 5, 7]  # Complete balanced tree
    root2_12 = [1, NULL, 2, NULL, NULL, NULL, 3, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 4, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 5, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 6, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 7]  # Right-skewed with all 7 values
    result12 = verifySameMultisetDifferentStructure(root1_12, root2_12)
    print(f"   Test 12 - 7 nodes, different structure: {result12}, expected=True {'PASS' if result12 else 'FAIL'}")
    
    # Test 13: Mirror structures
    root1_13 = [3, 1, 5, NULL, 2, 4, 6]  # Right-heavy at root
    root2_13 = [3, 1, 5, NULL, NULL, 4, 6, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 2]  # Different null positions
    result13 = verifySameMultisetDifferentStructure(root1_13, root2_13)
    print(f"   Test 13 - Same values, different null positions: {result13}, expected=True {'PASS' if result13 else 'FAIL'}")
    
    # Test 14: Only NULL values different
    root1_14 = [5, 3, 7, 1, NULL, 6, 8]
    root2_14 = [5, 3, 7, NULL, 1, 6, 8]
    result14 = verifySameMultisetDifferentStructure(root1_14, root2_14)
    print(f"   Test 14 - Same values but nulls in different positions: {result14}, expected=True {'PASS' if result14 else 'FAIL'}")
    
    # Test 15: Larger completely different structures, same values
    root1_15 = [6, 3, 8, 2, 5, 7, 9, 1, NULL, 4]  # Balanced with 9 values: 1,2,3,4,5,6,7,8,9
    root2_15 = [5, 3, 7, 2, 4, 6, 8, 1, NULL, NULL, NULL, NULL, NULL, NULL, 9]  # Different structure, same 9 values
    result15 = verifySameMultisetDifferentStructure(root1_15, root2_15)
    print(f"   Test 15 - Large trees, very different structures: {result15}, expected=True {'PASS' if result15 else 'FAIL'}")
    
    # Test 16: Empty vs non-empty
    root1_16 = []
    root2_16 = [1]
    result16 = verifySameMultisetDifferentStructure(root1_16, root2_16)
    print(f"   Test 16 - Empty vs single node: {result16}, expected=False {'PASS' if not result16 else 'FAIL'}")
    
    # Test 17: All NULL array vs empty array
    root1_17 = [NULL, NULL, NULL]
    root2_17 = []
    result17 = verifySameMultisetDifferentStructure(root1_17, root2_17)
    print(f"   Test 17 - All NULL vs empty: {result17}, expected=False {'PASS' if not result17 else 'FAIL'}")
    
    # Test 18: Duplicate values, different structures
    root1_18 = [5, 5, 5, 5, 5]  # All same value
    root2_18 = [5, NULL, 5, NULL, NULL, NULL, 5, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 5, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, NULL, 5]
    result18 = verifySameMultisetDifferentStructure(root1_18, root2_18)
    print(f"   Test 18 - Duplicate values, different structures: {result18}, expected=True {'PASS' if result18 else 'FAIL'}")
    
    # Test 19: Four nodes - all different structures
    root1_19 = [2, 1, 3, NULL, NULL, NULL, 4]  # 2 with left 1, right 3->4
    root2_19 = [3, 2, 4, 1]  # 3 with left 2->1, right 4
    result19 = verifySameMultisetDifferentStructure(root1_19, root2_19)
    print(f"   Test 19 - Four nodes, different arrangements: {result19}, expected=True {'PASS' if result19 else 'FAIL'}")
    
    # Test 20: Maximum depth difference
    root1_20 = [4, 2, 6, 1, 3, 5, 7]  # Depth 3, balanced
    root2_20 = [7, 6, NULL, 5, NULL, 4, NULL, 3, NULL, 2, NULL, 1]  # Depth 6, left-skewed
    result20 = verifySameMultisetDifferentStructure(root1_20, root2_20)
    print(f"   Test 20 - Max depth difference (3 vs 6): {result20}, expected=True {'PASS' if result20 else 'FAIL'}")
    
    # Test 13: findLongestArithmeticProgression
    print("\n13. findLongestArithmeticProgression tests:")
    print("-" * 80)
    
    # Test 1: Example from problem
    arr1 = [8, 1, -1, 0, 3, 6, 2, 4, 5, 7, 9]
    k1 = 2
    result1 = findLongestArithmeticProgression(arr1, k1)
    print(f"   Test 1 - Example: arr={arr1}, k={k1}")
    print(f"            Result: {result1}, expected=6 {'PASS' if result1 == 6 else 'FAIL'}")
    print(f"            Sequence: -1, 1, 3, 5, 7, 9")
    
    # Test 2: Simple sequence
    arr2 = [1, 2, 3, 4, 5]
    k2 = 1
    result2 = findLongestArithmeticProgression(arr2, k2)
    print(f"   Test 2 - Consecutive: arr={arr2}, k={k2}")
    print(f"            Result: {result2}, expected=5 {'PASS' if result2 == 5 else 'FAIL'}")
    
    # Test 3: No progression possible
    arr3 = [1, 3, 7, 15]
    k3 = 2
    result3 = findLongestArithmeticProgression(arr3, k3)
    print(f"   Test 3 - No full sequence: arr={arr3}, k={k3}")
    print(f"            Result: {result3}, expected=2 {'PASS' if result3 == 2 else 'FAIL'}")
    
    # Test 4: Single element
    arr4 = [5]
    k4 = 1
    result4 = findLongestArithmeticProgression(arr4, k4)
    print(f"   Test 4 - Single element: arr={arr4}, k={k4}")
    print(f"            Result: {result4}, expected=1 {'PASS' if result4 == 1 else 'FAIL'}")
    
    # Test 5: With duplicates
    arr5 = [1, 3, 5, 5, 7, 9, 9, 11]
    k5 = 2
    result5 = findLongestArithmeticProgression(arr5, k5)
    print(f"   Test 5 - With duplicates: arr={arr5}, k={k5}")
    print(f"            Result: {result5}, expected=6 {'PASS' if result5 == 6 else 'FAIL'}")
    print(f"            Sequence: 1, 3, 5, 7, 9, 11")
    
    # Test 6: Negative numbers
    arr6 = [-10, -6, -4, -2, 0, 2, 4]
    k6 = 2
    result6 = findLongestArithmeticProgression(arr6, k6)
    print(f"   Test 6 - Negative numbers: arr={arr6}, k={k6}")
    print(f"            Result: {result6}, expected=6 {'PASS' if result6 == 6 else 'FAIL'}")
    print(f"            Sequence: -6, -4, -2, 0, 2, 4")
    
    # Test 7: Multiple sequences, find longest
    arr7 = [1, 3, 5, 10, 20, 30, 40, 50]
    k7 = 10
    result7 = findLongestArithmeticProgression(arr7, k7)
    print(f"   Test 7 - Multiple sequences: arr={arr7}, k={k7}")
    print(f"            Result: {result7}, expected=5 {'PASS' if result7 == 5 else 'FAIL'}")
    print(f"            Sequence: 10, 20, 30, 40, 50")
    
    # Test 8: Large difference
    arr8 = [0, 100, 200, 300, 400, 500]
    k8 = 100
    result8 = findLongestArithmeticProgression(arr8, k8)
    print(f"   Test 8 - Large k: arr={arr8}, k={k8}")
    print(f"            Result: {result8}, expected=6 {'PASS' if result8 == 6 else 'FAIL'}")
    
    # Test 9: Unordered array
    arr9 = [9, 2, 5, 8, 11, 14, 3, 6]
    k9 = 3
    result9 = findLongestArithmeticProgression(arr9, k9)
    print(f"   Test 9 - Unordered: arr={arr9}, k={k9}")
    print(f"            Result: {result9}, expected=5 {'PASS' if result9 == 5 else 'FAIL'}")
    print(f"            Sequence: 2, 5, 8, 11, 14 (length 5)")
    
    # Test 10: Empty array
    arr10 = []
    k10 = 1
    result10 = findLongestArithmeticProgression(arr10, k10)
    print(f"   Test 10 - Empty array: arr={arr10}, k={k10}")
    print(f"             Result: {result10}, expected=0 {'PASS' if result10 == 0 else 'FAIL'}")
    
    # Test 11: k=1 with gaps
    arr11 = [1, 2, 4, 5, 6, 10, 11, 12, 13]
    k11 = 1
    result11 = findLongestArithmeticProgression(arr11, k11)
    print(f"   Test 11 - k=1 with gaps: arr={arr11}, k={k11}")
    print(f"             Result: {result11}, expected=4 {'PASS' if result11 == 4 else 'FAIL'}")
    print(f"             Sequence: 10, 11, 12, 13")
    
    # Test 12: All same value
    arr12 = [5, 5, 5, 5, 5]
    k12 = 0
    result12 = findLongestArithmeticProgression(arr12, k12)
    print(f"   Test 12 - All same (k=0): arr={arr12}, k={k12}")
    print(f"             Result: {result12}, expected=0 {'PASS' if result12 == 0 else 'FAIL'}")
    
    print("\n" + "=" * 80)
    print("TEST SUITE COMPLETE")
    print("=" * 80)
