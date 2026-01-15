#!/usr/bin/env python3
# Comprehensive test suite for findTaskPairForSlot with positive integers only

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

print("findTaskPairForSlot - Comprehensive Tests (Positive Integers Only)")
print("=" * 70)

tests = []

# Test 1: Basic case - first pair
result = findTaskPairForSlot([2, 7, 11, 15], 9)
expected = (0, 1)  # 2+7=9
tests.append((result, expected, "[2, 7, 11, 15], target=9"))

# Test 2: No pair found
result = findTaskPairForSlot([1, 2, 3], 10)
expected = (-1, -1)
tests.append((result, expected, "[1, 2, 3], target=10"))

# Test 3: Multiple pairs - returns first
result = findTaskPairForSlot([1, 2, 3, 4, 5], 5)
expected = (0, 3)  # 1+4=5
tests.append((result, expected, "[1, 2, 3, 4, 5], target=5"))

# Test 4: Last two elements
result = findTaskPairForSlot([10, 20, 30, 40], 70)
expected = (2, 3)  # 30+40=70
tests.append((result, expected, "[10, 20, 30, 40], target=70"))

# Test 5: Empty array
result = findTaskPairForSlot([], 5)
expected = (-1, -1)
tests.append((result, expected, "[], target=5"))

# Test 6: Single element
result = findTaskPairForSlot([5], 10)
expected = (-1, -1)
tests.append((result, expected, "[5], target=10"))

# Test 7: Two elements matching
result = findTaskPairForSlot([3, 7], 10)
expected = (0, 1)  # 3+7=10
tests.append((result, expected, "[3, 7], target=10"))

# Test 8: Two elements not matching
result = findTaskPairForSlot([3, 7], 15)
expected = (-1, -1)
tests.append((result, expected, "[3, 7], target=15"))

# Test 9: Large numbers
result = findTaskPairForSlot([1000, 2000, 3000], 4000)
expected = (0, 2)  # 1000+3000=4000
tests.append((result, expected, "[1000, 2000, 3000], target=4000"))

# Test 10: Consecutive numbers
result = findTaskPairForSlot([1, 2, 3, 4], 6)
expected = (1, 3)  # 2+4=6
tests.append((result, expected, "[1, 2, 3, 4], target=6"))

# Test 11: Duplicate values
result = findTaskPairForSlot([5, 5, 10], 10)
expected = (0, 1)  # 5+5=10
tests.append((result, expected, "[5, 5, 10], target=10"))

# Test 12: First and last
result = findTaskPairForSlot([1, 5, 10, 9], 10)
expected = (0, 3)  # 1+9=10
tests.append((result, expected, "[1, 5, 10, 9], target=10"))

# Test 13: Pair in middle
result = findTaskPairForSlot([100, 50, 75, 25, 200], 100)
expected = (2, 3)  # 75+25=100
tests.append((result, expected, "[100, 50, 75, 25, 200], target=100"))

# Test 14: All same values
result = findTaskPairForSlot([5, 5, 5, 5], 10)
expected = (0, 1)  # 5+5=10
tests.append((result, expected, "[5, 5, 5, 5], target=10"))

# Test 15: Ascending sequence
result = findTaskPairForSlot([1, 2, 3, 4, 5, 6, 7], 10)
expected = (2, 6)  # 3+7=10
tests.append((result, expected, "[1, 2, 3, 4, 5, 6, 7], target=10"))

# Test 16: Pair at end
result = findTaskPairForSlot([100, 200, 300, 150, 250], 400)
expected = (0, 2)  # 100+300=400, first pair found in iteration
tests.append((result, expected, "[100, 200, 300, 150, 250], target=400"))

# Test 17: Two pair candidates - returns first
result = findTaskPairForSlot([1, 3, 2, 4, 5], 6)
expected = (0, 4)  # 1+5=6
tests.append((result, expected, "[1, 3, 2, 4, 5], target=6"))

# Test 18: Very large target
result = findTaskPairForSlot([500, 1000, 1500, 2000, 2500], 3500)
expected = (1, 4)  # 1000+2500=3500
tests.append((result, expected, "[500, 1000, 1500, 2000, 2500], target=3500"))

# Test 19: Small numbers
result = findTaskPairForSlot([1, 1, 1, 1], 2)
expected = (0, 1)  # 1+1=2
tests.append((result, expected, "[1, 1, 1, 1], target=2"))

# Test 20: Specific pattern
result = findTaskPairForSlot([10, 11, 12, 13, 14, 15], 25)
expected = (0, 5)  # 10+15=25
tests.append((result, expected, "[10, 11, 12, 13, 14, 15], target=25"))

# Test 21: Unsorted array
result = findTaskPairForSlot([5, 1, 3, 2, 4], 6)
expected = (0, 1)  # 5+1=6
tests.append((result, expected, "[5, 1, 3, 2, 4], target=6"))

# Test 22: Larger array with multiple candidates
result = findTaskPairForSlot([2, 4, 6, 8, 10, 12], 12)
expected = (0, 4)  # 2+10=12
tests.append((result, expected, "[2, 4, 6, 8, 10, 12], target=12"))

# Test 23: Adjacent elements
result = findTaskPairForSlot([7, 3, 8, 2, 9], 10)
expected = (0, 1)  # 7+3=10
tests.append((result, expected, "[7, 3, 8, 2, 9], target=10"))

# Test 24: No consecutive pairs
result = findTaskPairForSlot([1, 10, 2, 9, 3, 8], 11)
expected = (0, 1)  # 1+10=11
tests.append((result, expected, "[1, 10, 2, 9, 3, 8], target=11"))

# Test 25: Long sequence with one pair
result = findTaskPairForSlot([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], 13)
expected = (0, 11)  # 1+12=13
tests.append((result, expected, "[1-12], target=13"))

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
