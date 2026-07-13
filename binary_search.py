def binary_search(arr, low, high, ele):
    while low <= high:
        mid = low + (high - 1) // 2
        if arr[mid] == ele:
            return mid
        elif arr[mid] < ele:
            low = mid + 1
        else:
            high = mid - 1
    return -1


# find the first occurrence and find the last occurence of the element using binary search


def first_occurence(arr, low, high, x, n):
    if high >= low:
        mid = low + (high - low) // 2
        if (mid == 0 or x > arr[mid - 1]) and arr[mid] == x:
            return mid
        elif x > arr[mid]:
            return first_occurence(arr, mid + 1, high, x, n)
        else:
            return first_occurence(arr, low, mid - 1, x, n)
    return -1


arr = [5, 7, 7, 8, 8, 10]
x = 8
n = len(arr) - 1
print(first_occurence(arr, 0, n, x, n))


def last_occurence(arr, high, low, x, n):
    if high >= low:
        mid = low + (high - low) // 2
        if (mid == n - 1 or x < arr[mid + 1]) and arr[mid] == x:
            return mid
        elif x < arr[mid]:
            return last_occurence(arr, low, mid - 1, x, n)
        else:
            return last_occurence(arr, mid + 1, high, x, n)
