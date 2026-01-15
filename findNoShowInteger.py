#给定一个未排序的整数数组，请找出其中没有出现的最小的正整数

def findMissingPositive(nums):
    """
    找出未排序的整数数组中没有出现的最小的正整数
    
    Args:
        nums: 整数数组
    
    Returns:
        最小的缺失正整数
    
    Examples:
        [1, 2, 0] -> 3
        [3, 4, -1, 1] -> 2
        [7, 8, 9, 11, 12] -> 1
    """
    # 方法1: 使用集合 (简单易懂)
    num_set = set(nums)
    missing = 1
    while missing in num_set:
        missing += 1
    return missing


def findMissingPositive_v2(nums):
    """
    方法2: 使用原地标记 (空间优化版本)
    时间复杂度: O(n), 空间复杂度: O(1)
    """
    n = len(nums)
    
    # 第1步: 将1到n范围内的数字放在对应的位置
    for i in range(n):
        # 反复交换，直到nums[i]在正确的位置或无法交换
        while 1 <= nums[i] <= n and nums[i] != nums[nums[i] - 1]:
            # 交换nums[i]和nums[nums[i]-1]
            correct_index = nums[i] - 1
            nums[i], nums[correct_index] = nums[correct_index], nums[i]
    
    # 第2步: 查找第一个不在正确位置的数字
    for i in range(n):
        if nums[i] != i + 1:
            return i + 1
    
    # 如果1到n都在正确位置，返回n+1
    return n + 1

def findMissingPositive_v3(nums):
    """
    方法3: 标记负数 (另一种空间优化版本)
    时间复杂度: O(n), 空间复杂度: O(1)
    """
    n = len(nums)
    
    # 第1步: 将非正数和大于n的数替换为n+1
    for i in range(n):
        if nums[i] <= 0 or nums[i] > n:
            nums[i] = n + 1
    
    # 第2步: 使用索引标记出现过的数字
    for i in range(n):
        num = abs(nums[i])
        if 1 <= num <= n:
            nums[num - 1] = -abs(nums[num - 1])
    
    # 第3步: 查找第一个正数的索引
    for i in range(n):
        if nums[i] > 0:
            return i + 1
    
    return n + 1

def findMissingPositive_v4(nums):
    """
    方法4: 使用额外数组 (空间换时间)
    时间复杂度: O(n), 空间复杂度: O(n)
    """
    n = len(nums)
    present = [False] * (n + 1)
    
    # 标记出现过的数字
    for num in nums:
        if 1 <= num <= n:
            present[num] = True
    
    # 查找第一个未标记的数字
    for i in range(1, n + 1):
        if not present[i]:
            return i
    
    return n + 1


# 测试代码
if __name__ == "__main__":
    # 测试用例1
    test1 = [1, 2, 0]
    print(f"测试1: {test1}")
    print(f"方法1结果: {findMissingPositive(test1)}")  # 输出: 3
    print()
    
    # 测试用例2
    test2 = [3, 4, -1, 1]
    print(f"测试2: {test2}")
    print(f"方法1结果: {findMissingPositive(test2)}")  # 输出: 2
    print()
    
    # 测试用例3
    test3 = [7, 8, 9, 11, 12]
    print(f"测试3: {test3}")
    print(f"方法1结果: {findMissingPositive(test3)}")  # 输出: 1
    print()
    
    # 测试用例4
    test4 = [1, 2, 3, 4, 5]
    print(f"测试4: {test4}")
    print(f"方法2结果: {findMissingPositive_v2(test4.copy())}")  # 输出: 6
    print()
    
    # 测试用例5
    test5 = [-1, -2, -3]
    print(f"测试5: {test5}")
    print(f"方法1结果: {findMissingPositive(test5)}")  # 输出: 1