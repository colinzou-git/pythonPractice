from selectSort import selectSort

def test_selectSortMinMax():
    print("Testing selectSortMinMax()\n")
    print("=" * 80)
    
    # Test 1: Reverse sorted array
    print("\nTest 1 - Reverse sorted array:")
    data1 = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
    s1 = selectSort(len(data1))
    s1.data = data1.copy()
    print(f"   Original: {data1}")
    s1.selectSortMinMax()
    expected1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    print(f"   Sorted:   {s1.data}")
    print(f"   Expected: {expected1}")
    print(f"   Result: {'PASS' if s1.data == expected1 else 'FAIL'}")
    
    # Test 2: Already sorted array
    print("\nTest 2 - Already sorted array:")
    data2 = [1, 2, 3, 4, 5]
    s2 = selectSort(len(data2))
    s2.data = data2.copy()
    print(f"   Original: {data2}")
    s2.selectSortMinMax()
    expected2 = [1, 2, 3, 4, 5]
    print(f"   Sorted:   {s2.data}")
    print(f"   Expected: {expected2}")
    print(f"   Result: {'PASS' if s2.data == expected2 else 'FAIL'}")
    
    # Test 3: Random array
    print("\nTest 3 - Random array:")
    data3 = [3, 7, 1, 9, 2, 8, 5, 4, 6]
    s3 = selectSort(len(data3))
    s3.data = data3.copy()
    print(f"   Original: {data3}")
    s3.selectSortMinMax()
    expected3 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(f"   Sorted:   {s3.data}")
    print(f"   Expected: {expected3}")
    print(f"   Result: {'PASS' if s3.data == expected3 else 'FAIL'}")
    
    # Test 4: Array with duplicates
    print("\nTest 4 - Array with duplicates:")
    data4 = [5, 2, 8, 2, 9, 1, 5, 5]
    s4 = selectSort(len(data4))
    s4.data = data4.copy()
    print(f"   Original: {data4}")
    s4.selectSortMinMax()
    expected4 = [1, 2, 2, 5, 5, 5, 8, 9]
    print(f"   Sorted:   {s4.data}")
    print(f"   Expected: {expected4}")
    print(f"   Result: {'PASS' if s4.data == expected4 else 'FAIL'}")
    
    # Test 5: Single element
    print("\nTest 5 - Single element:")
    data5 = [42]
    s5 = selectSort(len(data5))
    s5.data = data5.copy()
    print(f"   Original: {data5}")
    s5.selectSortMinMax()
    expected5 = [42]
    print(f"   Sorted:   {s5.data}")
    print(f"   Expected: {expected5}")
    print(f"   Result: {'PASS' if s5.data == expected5 else 'FAIL'}")
    
    # Test 6: Two elements
    print("\nTest 6 - Two elements:")
    data6 = [5, 2]
    s6 = selectSort(len(data6))
    s6.data = data6.copy()
    print(f"   Original: {data6}")
    s6.selectSortMinMax()
    expected6 = [2, 5]
    print(f"   Sorted:   {s6.data}")
    print(f"   Expected: {expected6}")
    print(f"   Result: {'PASS' if s6.data == expected6 else 'FAIL'}")
    
    # Test 7: All same elements
    print("\nTest 7 - All same elements:")
    data7 = [7, 7, 7, 7, 7]
    s7 = selectSort(len(data7))
    s7.data = data7.copy()
    print(f"   Original: {data7}")
    s7.selectSortMinMax()
    expected7 = [7, 7, 7, 7, 7]
    print(f"   Sorted:   {s7.data}")
    print(f"   Expected: {expected7}")
    print(f"   Result: {'PASS' if s7.data == expected7 else 'FAIL'}")
    
    # Test 8: Negative numbers
    print("\nTest 8 - Negative numbers:")
    data8 = [3, -1, 4, -5, 2, 0, -3]
    s8 = selectSort(len(data8))
    s8.data = data8.copy()
    print(f"   Original: {data8}")
    s8.selectSortMinMax()
    expected8 = [-5, -3, -1, 0, 2, 3, 4]
    print(f"   Sorted:   {s8.data}")
    print(f"   Expected: {expected8}")
    print(f"   Result: {'PASS' if s8.data == expected8 else 'FAIL'}")
    
    # Test 9: Odd length array
    print("\nTest 9 - Odd length array:")
    data9 = [9, 1, 8, 2, 7, 3, 6, 4, 5]
    s9 = selectSort(len(data9))
    s9.data = data9.copy()
    print(f"   Original: {data9}")
    s9.selectSortMinMax()
    expected9 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print(f"   Sorted:   {s9.data}")
    print(f"   Expected: {expected9}")
    print(f"   Result: {'PASS' if s9.data == expected9 else 'FAIL'}")
    
    # Test 10: Even length array
    print("\nTest 10 - Even length array:")
    data10 = [8, 1, 7, 2, 6, 3, 5, 4]
    s10 = selectSort(len(data10))
    s10.data = data10.copy()
    print(f"   Original: {data10}")
    s10.selectSortMinMax()
    expected10 = [1, 2, 3, 4, 5, 6, 7, 8]
    print(f"   Sorted:   {s10.data}")
    print(f"   Expected: {expected10}")
    print(f"   Result: {'PASS' if s10.data == expected10 else 'FAIL'}")
    
    print("\n" + "=" * 80)
    print("All tests completed!")

if __name__ == "__main__":
    test_selectSortMinMax()
