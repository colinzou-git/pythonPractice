# find the two numbers from the list which can sum to a target value.
nums = [1, 0, 4, 8, 6, 3]
total = 13
def sumTwoByHash(nums, total): # return index of two addends.
    d = dict()
    for i, n in enumerate(nums):
        diff = total - n
        if diff in d:
            return i, d[diff]
        d[n] = i 
    return None

def sumTwoByLoop(nums, total):
    length = len(nums)    
    for i, x in enumerate(nums):
        diff = total - x
        for j in range(i + 1, length):
            if diff == nums[j]:
                return i, j
    return None

def sumTwoInSortedByTwoPointers(nums, total):
    length = len(nums)
    j = length - 1
    nums = sorted(nums)
    print('sorted nums:', nums)
    for i in range(length - 1):
        totalCurrent = nums[i] + nums[j]
        if totalCurrent == total:
            return i, j
        elif totalCurrent > total:
            j -= 1
            totalCurrent = nums[i] + nums[j]
            if totalCurrent == total:
                return i, j
    return None    


def sum3(nums, total):
    result = list()
    length = len(nums)
    for i in range(length - 2):
        remaining = total - nums[i]
        d = dict()
        subNums = nums[i+1:]
        for m, n in enumerate(subNums):
            if n in d:
                result.append([nums[i], d[n], n])
            diff = remaining - n
            d[diff] = n
    return result

def sum2byDict(nums, idx, total): # return the list of two addends pairs
    d = dict()
    lst = list()
    for n in nums[idx:]:
        if n in d:
            lst.append([d[n], n])
        diff = total -n
        d[diff] = n
    return lst

def sum3byCallingSum2(nums, total):
    result = list()
    length = len(nums)
    for i in range(length - 2):
        remaining = total - nums[i]
        pairs = sum2byDict(nums, i+1, remaining)
        for p in pairs:
            result.append([nums[i], p[0], p[1]])
    return result

def sum4byCallingSum2(nums, total):
    result = list()
    length = len(nums)
    for i in range(length - 3):
        remaining = total - nums[i]
        triplets = sum3byCallingSum2(nums[i+1:], remaining)
        for t in triplets:
            result.append([nums[i], t[0], t[1], t[2]])
    return result

def copyList(lst):
    newLst = lst[2:]
    print('original list: ', lst)
    newLst[0] = 777
    print('copied list: ', newLst)
    print('original list: ', lst)


def sum4byDirectlyCallSum2(nums, total):
    result = list()
    length = len(nums)
    for i in range(length - 3):
        for j in range(i + 1, length - 2):
            remaining = total - nums[i] - nums[j]
            pairs = sum2byDict(nums, j+1, remaining)
            for p in pairs:
                result.append([nums[i], nums[j], p[0], p[1]])
    return result


def sum4ByHash(nums, total):
    result = list()
    length = len(nums)
    # Create a hash map: value -> list of indices
    value_to_indices = dict()
    for i, n in enumerate(nums):
        if n not in value_to_indices:
            value_to_indices[n] = []
        value_to_indices[n].append(i)
    
    # Iterate through all pairs (i, j) where i < j
    for i in range(length - 3):
        for j in range(i + 1, length - 2):
            # For the remaining pair, look up in hash map
            for k in range(j + 1, length - 1):
                needed = total - nums[i] - nums[j] - nums[k]
                if needed in value_to_indices:
                    # Get all indices where the needed value exists
                    for idx in value_to_indices[needed]:
                        if idx > k:  # Ensure unique quadruplet (all indices different and in order)
                            result.append([nums[i], nums[j], nums[k], needed])
                            break  # Avoid duplicates by only taking first match
    
    return result

def sumNbyRecurse(nums, target, n):
    """Recursively find all n-tuples that sum to target.
    Args:
        nums: list of numbers
        target: target sum
        n: number of elements to sum
    Returns:
        list of tuples that sum to target
    """
    if n == 2:
        # Base case: find pairs using hash
        return sum2byDict(nums, 0, target)
    
    result = []
    length = len(nums)
    
    # Try each number as the first element
    for i in range(length - n + 1):
        remaining_target = target - nums[i]
        # Recursively find (n-1)-tuples from remaining elements
        sub_results = sumNbyRecurse(nums[i+1:], remaining_target, n - 1)
        
        for sub in sub_results:
            result.append([nums[i]] + sub)
    
    return result

if __name__ == "__main__":
    print(sumTwoByHash(nums, total))
    print(sumTwoByLoop(nums, total))
    print(sumTwoInSortedByTwoPointers(nums, total))
    print(sum3(nums, total))
    #print(copyList(nums))
    print(sum3byCallingSum2(nums, total))
    print(sum4byCallingSum2(nums, total))
    print(sum4byDirectlyCallSum2(nums, total))
    print(sum4ByHash(nums, total))
    print(sumNbyRecurse(nums, total, 3))