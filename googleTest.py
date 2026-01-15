# 寻找对一个数组切割成多个片段的方法。当我们对每个片段排序后，整个数组就是有序的。
def maxChunksToSorted(arr):
    n = len(arr)
    maxLeft = [0] * n
    minRight = [0] * n
    maxLeft[0] = arr[0]
    for i in range(1, n):
        maxLeft[i] = max(maxLeft[i-1], arr[i])
    minRight[n-1] = arr[n-1]
    for i in range(n-2, -1, -1):
        minRight[i] = min(minRight[i+1], arr[i])
    result = 0
    for i in range(n-1):
        if maxLeft[i] <= minRight[i+1]:
            result += 1
    return result + 1
# 测试代码
if __name__ == "__main__":
    arr = [4,3,2,1,0]
    print(f"Max chunks to sorted for {arr} is {maxChunksToSorted(arr)}")
    arr = [1,0,2,3,4]
    print(f"Max chunks to sorted for {arr} is {maxChunksToSorted(arr)}")