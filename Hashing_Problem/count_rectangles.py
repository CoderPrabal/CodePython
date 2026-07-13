def count_rectangles(A, B):
    points = set(zip(A, B))
    print(points)
    count = 0
    for i in range(len(A)):
        print(i)
        for j in range(i + 1, len(A)):
            print((A[i], A[j]))
            print((B[i], B[j]))
            if A[i] != A[j] and B[i] != B[j]:
                if (A[i], B[j]) in points and (A[j], B[i]) in points:
                    count += 1
    return count


A = [1, 1, 2, 2, 3, 3]
B = [1, 2, 1, 2, 1, 2]
print(count_rectangles(A, B))
