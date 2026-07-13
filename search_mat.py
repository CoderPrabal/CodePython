matrix = [
    [1, 3, 5, 7],
    [10, 11, 16, 20],
    [23, 30, 34, 50],
]
element = 50


def binary_search(arr, ele):
    start, end = 0, len(arr) - 1
    while start <= end:
        mid = (start + end) // 2
        if arr[mid] == ele:
            return 1
        elif arr[mid] > ele:
            end = mid - 1
        else:
            start = mid + 1
    return -1


def solve(matrix, element):
    row, col = len(matrix), len(matrix[0])
    # selecting the row to be binary searched
    if matrix[0][0] > element:
        return 0
    search_row = 0
    for l in matrix:
        print(l[0])
        if l[0] > element:
            break
        search_row += 1
    print("The search row is ", search_row - 1)
    print("The element of the search row are ", matrix[search_row - 1])
    print(binary_search(matrix[search_row - 1], element))


solve(matrix, element)


def find_max_power(A):
    A.sort()
    n = len(A)
    prefix_sum = [0] * n
    prefix_sum[0] = A[0]
    for i in range(1, n):
        prefix_sum[i] = prefix_sum[i - 1] + A[i]

    idx = n - 1
    while idx > 0:
        if prefix_sum[idx - 1] < A[idx]:
            break
        idx = idx - 1
    return n - idx
