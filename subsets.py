def find_subsets_bitwise(s):
    n = len(s)
    subsets = []
    for i in range(2 ** n):
        subset = [s[j] for j in range(n) if (i & (1 << j)) > 0]
        subsets.append(subset)
    return subsets


s = [1, 2, 3]
result = find_subsets_bitwise(s)
print("Subsets of", s, ":", result)
