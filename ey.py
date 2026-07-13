'''
list_array = [4, 2, 1, 5, 8, 9, 10, 10, 2]
list_array_1 = [3, 7, 8, 2, 4, 9, 15, 17, 18, 4]
[2, 4, 9, 15, 17, 18]
final_output = [1, 5, 8, 9, 10]

l1 = [4, 2, 1, 5, 8, 9, 10, 10, 2]
index_ = l1[0]
{(start, end, len())}
{(0, 0, 1), (1, 1, 1), (2, 6, 5), ()}
l1[2:6 + 1] = [1, 5, 8, 9, 10]
'''


def increasing_order():
    list_array = [4, 2, 1, 5, 8, 9, 10, 10, 2]
    final = []
    count_idx = 0
    len_of_increasing_order = 1
    for idx in range(0, len(list_array) - 1):
        print(idx)
        if list_array[idx] >= list_array[idx + 1]:
            len_of_increasing_order += 1
            tuple_to_insert = (len_of_increasing_order, count_idx, idx)
            final.append(tuple_to_insert)
            count_idx = idx + 1
            len_of_increasing_order = 1

        else:

            len_of_increasing_order += 1
    print(final)
    final = final.sort()


# increasing_order()

print("Original list:", my_list)
print("Elements in increasing order:", increasing_elements_list)


def increasing():
    list_array = [4, 2, 1, 5, 8, 9, 10, 10, 2]
    start_index = 0
    end_index = 1
    distance = 1
    final_index_start = 0
    final_index_end = 0
    for i in range(0, len(list_array) - 1):
        if list_array[i] < list_array[i + 1]:
            end_index += 1
        else:
            if end_index - start_index == 1:
                distance = 1
                end_index = i
                start_index = i

            elif distance < end_index - start_index:
                final_index_start = start_index
                final_index_end = end_index - 1
                distance = end_index - start_index
                start_index = end_index - 1
                print(final_index_start, final_index_end, distance)
    print(final_index_start, final_index_end)


increasing()
