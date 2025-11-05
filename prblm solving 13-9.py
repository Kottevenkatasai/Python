# list1 = [1, 2, 3, 4, 5, 9, -32, -45]

# def find_element (input_list, input_index):
#     if input_index < -len(input_list) or input_index >= len(input_list):
#         return 'Invalid Index'
#     return input_list[input_index]

# index = int(input('Enter index to search for element'))
# list1 =  [1, 2, 3, 4, 5, 9, -32, -45]
# print(find_element(list1, index))






#Sum of elements in the list, Max, Min

# def max_element(input_list):
#     if len(input_list) == 0:
#         return 'Empty list'
#     input_list.sort()
#     return input_list[-1]
# list1 = [1, 2, 3, 4, 5, 9, -32, -45]



# max_ele = list1[0]
# for i in list1:
#     if i > max_ele:
#         max_ele = i
# print(max_ele)

# max_element(list1)
# print(list1)

list2 = [-3, -300, 10, 23, 45, 100, 700]
for j in range(0, len(list2)-1):
    flag = False
    for i in range(0, len(list2)-1):
     if list2[i] > list2[i+1]:
         falg = True
         list2[i], list2[i+1] = list2[i+1], list2[i]
    if falg == False:
        break
    print(list2)
