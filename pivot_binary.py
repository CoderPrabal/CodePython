def search(A, B):
    val = -1
    if A[0] < A[len(A) - 1]:
        binary_search(A, 0, len(A), B)
    else:
        # find pivot
        p = pivot(A, 0, len(A))
        print(f"{p},{A[p]},{B}")
        val = binary_search(A, 0, p - 1, B)
        print(f"If {val}")
        if val!=-1:
            return val
        else:
            val = binary_search(A, p, len(A) - 1, B)
            print(f"Else{val}")
    return val


def binary_search(arr, start, end, B):
    while start <= end:
        mid = (start + end) // 2
        print(f"{mid}")
        if arr[mid] == B:
            return mid
        elif arr[mid] > B:
            end = mid - 1
        else:
            start = mid + 1
    return -1


def pivot(arr, start, end):
    while start <= end:
        mid = (start + end) // 2
        if arr[mid] > arr[len(arr) - 1]:
            start = mid + 1
        else:
            end = mid - 1
    return start


arr=[ 180, 181, 182, 183, 184, 187, 188, 189, 191, 192, 193, 194, 195, 196, 201, 202, 203, 204, 3, 4, 5, 6, 7, 8, 9, 10, 14, 16, 17, 18, 19, 23, 26, 27, 28, 29, 32, 33, 36, 37, 38, 39, 41, 42, 43, 45, 48, 51, 52, 53, 54, 56, 62, 63, 64, 67, 69, 72, 73, 75, 77, 78, 79, 83, 85, 87, 90, 91, 92, 93, 96, 98, 99, 101, 102, 104, 105, 106, 107, 108, 109, 111, 113, 115, 116, 118, 119, 120, 122, 123, 124, 126, 127, 129, 130, 135, 137, 138, 139, 143, 144, 145, 147, 149, 152, 155, 156, 160, 162, 163, 164, 166, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177 ]

print(search(arr,42))