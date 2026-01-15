# Find the Smallest Missing Positive Integer
# Given an unsorted array of integers, find the smallest positive integer not 
# present in the array in O(n) time and O(1) extra space.
# Example
# Input, orderNumbers = [3, 4, -1, 1]
# Output, 2
def findSmallestMissingPositive(orderNumbers):
    # Write your code here
    Len = len(orderNumbers)
    if not Len:
        return 1
    if Len == 1:
        if orderNumbers[0] == 1:
            return 2
        else:
            return 1
    i = 0
    while i < Len:
        targetI = orderNumbers[i] - 1
        if 0 < orderNumbers[i] <= Len and orderNumbers[i] != orderNumbers[targetI]:
            orderNumbers[i], orderNumbers[targetI] = orderNumbers[targetI], orderNumbers[i]
        else:
            i += 1
    for i, v in enumerate(orderNumbers):
        if i != (v-1):
            return i +1
    return i+2
# Given a string containing letters, digits, and symbols, determine if it reads the same forwards and backwards when considering only alphabetic characters (case-insensitive).
#Example
#Input, code = A1b2B!a
#Output, 1
def palindromeCode(code):
    filtered_chars = [c.lower() for c in code if c.isalpha()]
    return 1 if filtered_chars == filtered_chars[::-1] else 0
import re
def palindromeCodeRe(code):
    s = re.sub(r'[^a-zA-Z]', '', code).lower()
    return 1 if s == s[::-1] else 0
def palindromeCodeReFindall(code):
    L = re.findall(r'[a-zA-Z]', code)
    s = "".join(L).lower()
    return 1 if s == s[::-1] else 0
#Given two strings s1 and s2, return 1 if s2 is a rotation of s1 but not #identical to s1, otherwise return 0.
#Example, 
# Input: s1 = abcde, s2 = cdeab
# Output: 1
def isNonTrivialRotation(s1, s2):
    # Write your code here
    if s1 == s2 or len(s1) != len(s2):
        return 0
    L = len(s1)
    i =0
    while i < L:
        sL = s1[:i+1]
        sR = s1[i+1:]
        if s2 == (sR + sL):
            return 1
        i +=1
    return 0
def is_rotation_but_not_identicalV2(s1: str, s2: str) -> int:
    # Must be same length to be a rotation
    if len(s1) != len(s2):
        return 0
    # Must not be identical
    if s1 == s2:
        return 0
    # Rotation check: s2 must be a substring of s1+s1
    return 1 if s2 in (s1 + s1) else 0
# Example
s1 = "abcde"
s2 = "cdeab"
print(is_rotation_but_not_identicalV2(s1, s2))  # 1

# Given an array of intervals where each interval has a start and end time, 
# return the maximum number of non-overlapping intervals.
# Example 1
# Input: meetings = [[1, 2], [2, 3], [3, 4], [1, 3]]
# Output: 3
def maximizeNonOverlappingMeetings(meetings):
    # Key idea: always pick the interval that ends the earliest, then skip the overlapping ones. Because it leaves more space for the remaining intervals. Greedy algorithm: at each step, make the locally optimal choice, so that leaves more space for the remaining choices.
    L = len(meetings)
    if not L:
        return 0
    if L == 1:
        return 1
    meetings.sort(key=lambda x: x[1])
    r = 0
    i = j =0
    while i < L:
        fm = meetings[i]
        j = i + 1
        while j < L:
            sm = meetings[j]
            if (fm[1] > sm[0]):
                j += 1
                continue
            r +=1
            break
        i = j
    return r + 1
#Given a string, check if all brackets ('()', '{}', '[]') are properly matched #and nested. Return 1 if valid, otherwise return 0.
#Example: Input
#code_snippet = if (a[0] > b[1]) { doSomething(); }
#Output: 1
def areBracketsProperlyMatched(code_snippet):
    # Write your code here
    d = {'(': ')', '[': ']', '{': '}'}
    stack = []
    
    # Iterate through each character in the code snippet
    for char in code_snippet:
        if char in d:
            # If opening bracket, push to stack
            stack.append(char)
        elif char in d.values():
            # If closing bracket, check if it matches the most recent opening bracket
            if not stack:
                # Closing bracket without matching opening bracket
                return 0
            if d[stack.pop()] != char:
                # Closing bracket doesn't match the opening bracket
                return 0
    
    # All brackets are properly matched if stack is empty
    return 1 if not stack else 0
# Min-Tracking Stack Implementation
# Implement a stack that supports push, pop, top, and getMin operations in O(1) # time, where getMin returns the minimum element. 
# Example # Input 
# n = 10
# operations = ['push 2', 'push 0', 'push 3', 'push 0', 'getMin', 'pop', # 'getMin', 'pop', 'top', 'getMin']
# Output [0,0,0,0]
# Explanation
# 
# - push 2 → stack = [2], min = 2 2. 
# - push 0 → stack = [2,0], min = 0 3.
# - push 3 → stack = [2,0,3], min = 0 4. 
# - push 0 → stack = [2,0,3,0], min = 0 5. 
# - getMin → returns 0 6. 
# - pop → removes 0, stack = [2,0,3], min = 0 7. 
# - getMin → returns 0 8. 
# - pop → removes 3, stack = [2,0], min = 0 9. 
# - top → returns 0 10. getMin → returns 0
def processCouponStackOperations(operations):
    # Write your code here
    # Use a stack to store values and a separate min_stack to track minimums
    stack = []
    min_stack = []
    result = []
    
    for cmd in operations:
        parts = cmd.split()
        operation = parts[0]
        
        if operation == 'push':
            value = int(parts[1])
            stack.append(value)
            
            # Track minimum: if min_stack is empty or value is smaller, push to min_stack
            if not min_stack or value <= min_stack[-1]:
                min_stack.append(value)
        
        elif operation == 'pop':
            if stack:
                popped = stack.pop()
                # If popped value was the minimum, also pop from min_stack
                if popped == min_stack[-1]:
                    min_stack.pop()
        
        elif operation == 'top':
            if stack:
                result.append(stack[-1])
        
        elif operation == 'getMin':
            if min_stack:
                result.append(min_stack[-1])
    return result
# Given the head of a singly linked list and an integer k, remove the k-th node # from the end in one traversal and return the new head. If k is invalid, return # the original list.
# Example:
# Input: head = [1, 2, 3, 4, 5], k = 2
# Output: [1, 2, 4, 5]
# Complete the 'removeKthNodeFromEnd' function below.
#
# The function is expected to return an INTEGER_SINGLY_LINKED_LIST.
# The function accepts following parameters:
#  1. INTEGER_SINGLY_LINKED_LIST head
#  2. INTEGER k
#
# For your reference:
#
# SinglyLinkedListNode:
#     int data
#     SinglyLinkedListNode next
# Complete the 'removeKthNodeFromEnd' function below.
class SinglyLinkedListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
def removeKthNodeFromEnd(head, k):
    # Write your code here
    if not head:
        return head
    
    # Create a single dummy node pointing to head
    dummy = SinglyLinkedListNode(0)
    dummy.next = head
    
    # Use two pointers: fast and slow
    # fast pointer moves k+1 steps ahead, then both move together
    # This way, slow pointer will be just before the node to remove
    fast = dummy
    slow = dummy
    
    # Move fast pointer k+2 steps ahead
    for i in range(k + 2):
        if not fast:
            # k is larger than list length, return original head
            return head
        fast = fast.next
    
    # Move both pointers until fast reaches the end
    while fast:
        fast = fast.next
        slow = slow.next
    
    # Remove the k-th node
    slow.next = slow.next.next
    
    return dummy.next

if __name__ == "__main__":
    orderNumbers = [3, 4, -1, 1]
    print(f"{findSmallestMissingPositive(orderNumbers)}") 
    orderNumbers = [0]     
    print(f"{findSmallestMissingPositive(orderNumbers)}") 
    code = "A1b2B!a"
    print(f"{palindromeCode(code)}")
    print(f"{palindromeCodeRe(code)}")
    print(f"{palindromeCodeReFindall(code)}")
    print(f"{isNonTrivialRotation('abcde', 'cdeab')}")
    print(f"{maximizeNonOverlappingMeetings([[1, 2], [2, 3], [3, 4], [1, 3]])}")
    print(f"{areBracketsProperlyMatched('if (a[0] > b[1]) { doSomething(); }')}")
    print(f"{processCouponStackOperations(['push 2', 'push 0', 'push 3', 'push 0', 'getMin', 'pop', 'getMin', 'pop', 'top', 'getMin'])}")
    
    # Helper function to create linked list from list and convert result back to list
    def create_linked_list(values):
        if not values:
            return None
        head = SinglyLinkedListNode(values[0])
        current = head
        for val in values[1:]:
            current.next = SinglyLinkedListNode(val)
            current = current.next
        return head
    
    def linked_list_to_list(head):
        result = []
        current = head
        while current:
            result.append(current.val)
            current = current.next
        return result
    
    # Test cases for removeKthNodeFromEnd
    print("\nremoveKthNodeFromEnd tests:")
    
    # Test 1: Remove 2nd node from end in [1,2,3,4,5]
    head1 = create_linked_list([1, 2, 3, 4, 5])
    result1 = removeKthNodeFromEnd(head1, 2)
    print(f"Test 1 - Remove 2nd from end [1,2,3,4,5]: {linked_list_to_list(result1)}")  # Expected: [1,2,3,5]
    
    # Test 2: Remove last node in [1,2]
    head2 = create_linked_list([1, 2])
    result2 = removeKthNodeFromEnd(head2, 1)
    print(f"Test 2 - Remove last node [1,2]: {linked_list_to_list(result2)}")  # Expected: [1]
    
    # Test 3: Remove first node in [1]
    head3 = create_linked_list([1])
    result3 = removeKthNodeFromEnd(head3, 1)
    print(f"Test 3 - Remove only node [1]: {linked_list_to_list(result3)}")  # Expected: []
    
    # Test 4: Remove first node in [1,2]
    head4 = create_linked_list([1, 2])
    result4 = removeKthNodeFromEnd(head4, 2)
    print(f"Test 4 - Remove first node [1,2]: {linked_list_to_list(result4)}")  # Expected: [2]
    
    # Test 5: Remove from longer list
    head5 = create_linked_list([1, 2, 3, 4, 5, 6, 7])
    result5 = removeKthNodeFromEnd(head5, 3)
    print(f"Test 5 - Remove 3rd from end [1-7]: {linked_list_to_list(result5)}")  # Expected: [1,2,3,4,5,7]
    
    # Test 6: k larger than list length
    head6 = create_linked_list([1, 2])
    result6 = removeKthNodeFromEnd(head6, 5)
    print(f"Test 6 - k larger than length [1,2], k=5: {linked_list_to_list(result6)}")  # Expected: [1,2]
      
           