result = []

freq_map = {}


def get_freq(list_freq):
    for i in range(len(list_freq)):
        if list_freq[i] in freq_map:
            freq_map[list_freq[i]] = freq_map[list_freq[i]] + 1
        else:
            freq_map[list_freq[i]] = 1


def gen_sub_without_repeats(curr, index, len_arr, arr):
    if index == len_arr:
        subset = []
        for i in range(len_arr - 1):
            if curr[i] != 0:
                subset.extend(curr[i] * freq_map[curr[i]])
        result.append(subset)
        return
    for i in range(0, freq_map[sub_set[index]]):
        curr[index] = i
        gen_sub_without_repeats(curr, index + 1, len_arr, arr)


sub_set = [1, 1, 3]
get_freq(sub_set)
print(freq_map)
gen_sub_without_repeats([0] * len(sub_set), 0, 4, sub_set)
print(result)
# print(len(result))
