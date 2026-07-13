def is_possible(stalls, cows, dist):
    count = 1
    last_pos = stalls[0]

    for i in range(1, len(stalls)):
        if stalls[i] - last_pos >= dist:
            count += 1
            last_pos = stalls[i]
            if count == cows:
                return True
    return False


def aggressive_cows(A, B):
    A.sort()
    low, high = 1, A[-1] - A[0]
    ans = 0

    while low <= high:
        mid = (low + high) // 2
        if is_possible(A, B, mid):
            ans = mid
            low = mid + 1  # try for larger distance
        else:
            high = mid - 1  # try for smaller distance
    return ans


A = [0, 100000]
B = 2

print(aggressive_cows(A, B))
