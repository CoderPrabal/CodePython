def one_two(curr_arr, index, len_curr_arr):
    if index == len_curr_arr:
        print(curr_arr)
        return
    curr_arr[index] = 1
    one_two(curr_arr, index + 1, len_curr_arr)
    curr_arr[index] = 2
    one_two(curr_arr, index + 1, len_curr_arr)


curr_arr = [1, 1, 1]
index = 0
len_curr_arr = 3
one_two(curr_arr, index, len_curr_arr)
