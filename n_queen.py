def perm_with_swap(arr, start=0):
    if start == len(arr) - 1:
        print(arr)
    for i in range(start, len(arr)):
        arr[start], arr[i] = arr[i], arr[start]
        perm_with_swap(arr, start + 1)
        arr[start], arr[i] = arr[i], arr[start]


def subsets(arr):
    n = len(arr)
    subsets_output = []
    for i in range(2 ** n):
        subset = []
        for j in range(n):
            if i & (1 << j) > 0:
                subset.append(arr[j])
        subsets_output.append(subset)
    print(subsets_output)


subsets(arr=[1, 2, 3])
