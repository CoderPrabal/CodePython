def perm_swaps(arr, start=0):
    if start == len(arr) - 1:
        print(arr)
    for i in range(start, len(arr)):
        arr[i], arr[start] = arr[start], arr[i]
        perm_swaps(arr, start + 1)
        arr[i], arr[start] = arr[start], arr[i]


arr = [1, 2, 3]
perm_swaps(arr)
