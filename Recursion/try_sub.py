result = []


def gen_sub(curr, index, len_arr, arr):
    if index == len_arr:
        subset = []
        for i in range(len_arr):
            if curr[i] == 1:
                subset.append(arr[i])
        result.append(subset)
        return
    curr[index] = 0
    gen_sub(curr, index + 1, len_arr, arr)
    curr[index] = 1
    gen_sub(curr, index + 1, len_arr, arr)


sub_set = [1, 2, 2, 3, 4]
gen_sub([0] * len(sub_set), 0, 4, sub_set)
print(result)
print(len(result))

'''
Subsets 
1,2,3
1
2
3
0,0,1-> 3
000
001
[0,0,0,0]

113
1->2 3->1
0/1/2 0/1

0,0
1,
'''
