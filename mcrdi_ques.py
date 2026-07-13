input = ['Flow', 'Flower', 'Flowerish']
# output = flo
print(input)
c_p = []
for i in input[0]:
    c_p.append(i)

for j in input[1:]:
    check_for_prefix = j
    len_p = len(c_p)
    index_c_p = 0
    # check_for_prefix='floer'
    for check_val in check_for_prefix:
        if len_p == index_c_p:
            break
        if check_val == c_p[index_c_p]:
            index_c_p = index_c_p + 1
        else:
            c_p = c_p[:index_c_p]
            break
if len(c_p) == 0:
    print("No common prefix")
else:
    print("".join(c_p))

# input = [flow, afloer, flowerish]
# output = None

# input=['Pra','Prab',"Prabal"]

# c_p=['P','r','a']

# [flow, flower, flowerish]
# output: flow

list = ['f', 'l', 'o', 'w']
# input2=[]
