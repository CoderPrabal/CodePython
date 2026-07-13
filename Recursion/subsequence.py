def subsequence(lst):
    if len(lst) == 0:
        return [[]]
    else:
        sub_without_current = subsequence(lst[1:])
        sub_with_current = [[lst[0]] + sub for sub in sub_without_current]
        return sub_with_current + sub_without_current


def find_sub(lst):
    if len(lst) == 0:
        return [[]]
    else:
        sub_without_current = find_sub(lst[1:])
        sub_with_current = [lst[0] + sub for sub in find_sub(sub_without_current)]
