'''

Given an array of integers nums sorted in non-decreasing order, find the starting and ending position of a given target value.
If target is not found in the array, return [-1, -1].
Example 1:
Input: nums = [5,7,7,8,8,10], target = 8
Output: [3,4]
Example 2:
Input: nums = [5,7,7,8,8,10], target = 6
Output: [-1,-1]

Example 3:
Input: nums = [], target = 0
Output: [-1,-1]
'''


def find_first_last_occurence(nums, target):
    first_last = [-1, -1]
    # update the start
    if len(nums) == 0:
        return first_last
    for ele_idx in range(0, len(nums)):
        if target == nums[ele_idx]:
            first_last[0] = ele_idx
            break
    length_of_num = len(nums)
    for ele_idx in reversed(range(length_of_num)):
        if target == nums[ele_idx]:
            first_last[1] = ele_idx
            break
    return first_last


def first_occurence(arr, low, high, target, n):
    if high >= low:
        mid = low + (high - low) // 2
        if (mid == 0 or arr[mid - 1] < target) and arr[mid] == target:
            return mid
        elif arr[mid] < target:
            return first_occurence(arr, mid + 1, high, target, n)
        else:
            return first_occurence(arr, low, mid - 1, target, n)
    return -1


# arr = [5,7,7,8,8,10]
# x=8
# n=len(arr)-1
# print(first_occurence(arr,0,n,x,n))

nums = [5, 7, 7, 8, 8, 10]
target = 8
print(first_occurence(nums, 0, len(nums) - 1, target, len(nums) - 1))
