def permutations(lst):
    if len(lst) == 0:
        return [[]]

    result = []
    for i in range(len(lst)):
        current = lst[i]
        remaining = lst[:i] + lst[i + 1:]
        perms = permutations(remaining)
        for perm in perms:
            result.append([current] + perm)
    return result


# Example usage:
my_list = [1, 2, 3]
print(permutations(my_list))


def permutation_with_repeats(lst):
    results = []

    def backtrack(current_perm, remaining_elements):
        if len(remaining_elements) == 0:
            results.append(current_perm)
            return
        seen = set()
        for i in range(len(remaining_elements)):
            if remaining_elements[i] not in seen:
                seen.add(remaining_elements[i])
                backtrack(current_perm + [remaining_elements[i]], remaining_elements[:i] + remaining_elements[i + 1:])
