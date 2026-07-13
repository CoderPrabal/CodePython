def solve(A):
    start, end = 0, len(A) - 1
    while start <= end:
        mid = (start + end) // 2
        left = A[mid - 1] if mid > 0 else float("-inf")
        right = A[mid + 1] if mid < len(A) - 1 else float("-inf")
        if left <= A[mid] <= right:
            return A[mid]
        elif A[mid] < right:
            start = mid + 1
        else:
            end = mid - 1


def findPeakElement(A):
    low = 0
    high = len(A) - 1

    while low <= high:
        mid = (low + high) // 2
        left = A[mid - 1] if mid > 0 else float('-inf')
        right = A[mid + 1] if mid < len(A) - 1 else float('-inf')

        if A[mid] >= left and A[mid] >= right:
            return A[mid]
        elif A[mid] < right:
            low = mid + 1
        else:
            high = mid - 1

    return -1  # fallback


def sqrt(N):
    start = 0
    end = N
    while start <= end:
        mid = (start + end) // 2
        print(f"Mid {mid}")
        if (mid * mid <= N) and ((mid + 1) * (mid + 1)) > N:
            print(f"Mid {mid}")
            return mid
        elif (mid * mid) > N:
            end = mid - 1
        else:
            start = mid + 1


def val_smaller_than_mid(arr, mid):
    count = 0
    for i in arr:
        if i <= mid:
            count = count + 1
    return count


def find_kth_smallest_number(arr, k):
    start = min(arr)
    end = max(arr)
    while start <= end:
        mid = (start + end) // 2
        val_smaller = val_smaller_than_mid(arr, mid)
        val_smaller_than_1 = val_smaller_than_mid(arr, mid - 1)
        if val_smaller == k and val_smaller_than_1 < k:
            return mid
        if val_smaller < k:
            start = mid + 1
        else:
            end = mid - 1


print(find_kth_smallest_number([10, 15, 12, 11, 5, 3, 20, 16], 5))


def possible_distance(stalls, number_of_cows, distance):
    count = 1
    last_pos = stalls[0]
    for i in range(1, len(stalls)):
        if stalls[i] - last_pos >= distance:
            count += 1
            last_pos = stalls[i]
        if count == number_of_cows:
            return True
    return False


def aggressive_cows(stalls, number_of_cows):
    dist_start = 1
    result = 0
    dist_end = max(stalls) - min(stalls)
    while dist_start <= dist_end:
        mid = (dist_start + dist_end) // 2
        if possible_distance(stalls, number_of_cows, mid):
            result = mid
            dist_start = mid + 1
        else:
            dist_end = mid - 1
    return result


def solve(A, B):
    set_val = set()
    pair = 0
    for ele in A:
        if abs(B - ele) in set_val:
            pair += 1
        set_val.add(ele)
    print(pair)
    return pair // 2


A = [1, 2, 3, 4]
B = 7
solve(A, B)
