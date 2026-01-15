#!/usr/bin/env python3
# Comprehensive test suite for canPlaceSecurityCameras (N-Queens variant)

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

print("canPlaceSecurityCameras - Comprehensive Tests")
print("=" * 70)

tests = []

# Test 1: 1x1 empty
result = canPlaceSecurityCameras(1, [[0]])
expected = True
tests.append((result, expected, "1x1 empty grid"))

# Test 2: 2x2 empty (no N-Queens solution)
result = canPlaceSecurityCameras(2, [[0, 0], [0, 0]])
expected = False
tests.append((result, expected, "2x2 empty grid (no solution)"))

# Test 3: 3x3 empty (no N-Queens solution)
result = canPlaceSecurityCameras(3, [[0]*3 for _ in range(3)])
expected = False
tests.append((result, expected, "3x3 empty grid (no solution)"))

# Test 4: 4x4 empty (has solution)
result = canPlaceSecurityCameras(4, [[0]*4 for _ in range(4)])
expected = True
tests.append((result, expected, "4x4 empty grid (has solution)"))

# Test 5: 5x5 empty (has solution)
result = canPlaceSecurityCameras(5, [[0]*5 for _ in range(5)])
expected = True
tests.append((result, expected, "5x5 empty grid (has solution)"))

# Test 6: 6x6 empty (has solution)
result = canPlaceSecurityCameras(6, [[0]*6 for _ in range(6)])
expected = True
tests.append((result, expected, "6x6 empty grid (has solution)"))

# Test 7: 4x4 all blocked
result = canPlaceSecurityCameras(4, [[1]*4 for _ in range(4)])
expected = False
tests.append((result, expected, "4x4 all blocked"))

# Test 8: 4x4 first row blocked
grid = [[1, 1, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
result = canPlaceSecurityCameras(4, grid)
expected = False
tests.append((result, expected, "4x4 first row blocked (can't place 1st camera)"))

# Test 9: 4x4 middle row blocked
grid = [[0, 0, 0, 0], [1, 1, 1, 1], [0, 0, 0, 0], [0, 0, 0, 0]]
result = canPlaceSecurityCameras(4, grid)
expected = False
tests.append((result, expected, "4x4 middle row blocked (can't place 2nd camera)"))

# Test 10: 4x4 diagonal open (main diagonal)
grid = [[0, 1, 1, 1], [1, 0, 1, 1], [1, 1, 0, 1], [1, 1, 1, 0]]
result = canPlaceSecurityCameras(4, grid)
expected = False
tests.append((result, expected, "4x4 main diagonal open (blocked by conflicts)"))

# Test 11: 4x4 one blocked cell in first row
grid = [[0, 1, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
result = canPlaceSecurityCameras(4, grid)
expected = True
tests.append((result, expected, "4x4 one cell blocked (still has solution)"))

# Test 12: 4x4 corner blocked
grid = [[1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 1]]
result = canPlaceSecurityCameras(4, grid)
expected = True
tests.append((result, expected, "4x4 two corners blocked"))

# Test 13: 5x5 top-left corner blocked
grid = [[1, 0, 0, 0, 0]] + [[0]*5 for _ in range(4)]
result = canPlaceSecurityCameras(5, grid)
expected = True
tests.append((result, expected, "5x5 top-left blocked (still has solution)"))

# Test 14: 6x6 empty
result = canPlaceSecurityCameras(6, [[0]*6 for _ in range(6)])
expected = True
tests.append((result, expected, "6x6 empty grid (has solution)"))

# Test 15: 7x7 empty
result = canPlaceSecurityCameras(7, [[0]*7 for _ in range(7)])
expected = True
tests.append((result, expected, "7x7 empty grid (has solution)"))

# Test 16: 4x4 scattered blocks
grid = [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0]]
result = canPlaceSecurityCameras(4, grid)
expected = False
tests.append((result, expected, "4x4 scattered blocks (blocks all solutions)"))

# Test 17: 4x4 sparse blocks
grid = [[0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 1, 0, 0]]
result = canPlaceSecurityCameras(4, grid)
expected = True
tests.append((result, expected, "4x4 sparse blocks (still has solution)"))

# Test 18: 5x5 checkerboard pattern (0s only)
grid = []
for i in range(5):
    row = []
    for j in range(5):
        row.append(0)  # all empty
    grid.append(row)
result = canPlaceSecurityCameras(5, grid)
expected = True
tests.append((result, expected, "5x5 all empty (has solution)"))

# Test 19: 4x4 specific blocked pattern
grid = [[0, 0, 1, 0], [0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]]
result = canPlaceSecurityCameras(4, grid)
expected = True
tests.append((result, expected, "4x4 one block in first row (still solvable)"))

# Test 20: 8x8 empty (classic chess board)
result = canPlaceSecurityCameras(8, [[0]*8 for _ in range(8)])
expected = True
tests.append((result, expected, "8x8 empty (classic N-Queens, has solution)"))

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

