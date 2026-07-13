def increasing_subsequence():
    list_array = [4, 2, 1, 5, 8, 9, 10, 10, 2]
    current = [list_array[0]]
    max_sub = [list_array[0]]
    for i in range(1, len(list_array)):
        if list_array[i] > current[-1]:
            current.append(list_array[i])
        else:
            current = [list_array[i]]
        if len(max_sub) < len(current):
            max_sub = current.copy()
    print(max_sub)


increasing_subsequence()
