import random

def createListRandom(n):
    lst = list()
    for i in range(n):
        lst.append(random.randint(0, n))
    return lst
# Binary Search: all nums are distinct and sorted
def binSearch(nums, target):
    # Write your code here
    L = len(nums)   
    if not L:
        return -1 
    Lp = 0
    rp = L - 1
    while Lp <= rp:
        mid = (rp + Lp) // 2
        if nums[mid] == target:
            return mid
        if target > nums[mid]:
            Lp = mid + 1
        else:
            rp = mid - 1
    return -1        
# Binary Search: nums may have duplicates and sorted. Return the first index of target
def binSearchFirst(nums, target):
    # Write your code here
    L = len(nums)
    result = -1
    if not L:
        return result
    Lp = 0
    rp = L - 1
    while Lp <= rp:
        mid = (Lp + rp) // 2
        if target == nums[mid]:
            if result == -1:
                result = mid
                rp = mid - 1
            elif result > mid:
                result = mid
                rp = mid - 1
            else:
                return result
        elif target > nums[mid]:
            Lp = mid + 1
        elif target < nums[mid]:
            rp = mid - 1
    return result
if __name__ == "__main__": 
    r = 10
    lst = createListRandom(r)
    print(f"Original list: {lst}")
    lst.sort()
    print(f"Sorted list: {lst}")
    idxList = list(range(r))
    print(f"Index of  r: {idxList}")
    x = lst[random.randint(0, r-1)]
    print(f"Find {x} in the list at index {binSearch(lst, x)}")
    print(f"Find first {x} in the list at index {binSearchFirst(lst, x)}")
    