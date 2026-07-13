def find_max_k(arr, x):
    n = len(arr)
    left, right = 1, n
    result = 0

    while left <= right:
        mid = (left + right) // 2
        found = False
        sum_window = sum(arr[:mid])
        if sum_window > x:
            found = True
        for i in range(mid, n):
            sum_window = sum_window + arr[i] - arr[i - mid]
