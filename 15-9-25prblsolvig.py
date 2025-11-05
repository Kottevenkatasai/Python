#Reverse a list
# list1 = [10, 20, 30, 50, -90, 67]
#M1
# list1.reverse()
# print(list1)

#m2
# list1 = list1[: : -1]
# print(list1)

#m3
# new_list = []
# for i in list1:
#     new_list.insert(0, i)
# print(new_list)
# list1 = new_list
# print(new_list)

#m4
# for ind in range(0, len(list1)):
#     print(ind)
#     print(list1[ind])


#m5
list1 = [10, 20, 30, 50, -90, 67]
# for ind in range(len(list1) -1, -1, -1):
#     print(ind)
#     print(list1[ind])
    
    
    
#m6
# new_list = []
# for ind in range(len(list1)):
#     new_list.append(ind)
# print(new_list)
# list1 = new_list
# print(new_list)


#Efficient apporach
#two point approacherr
list1 = [10, 20, 30, 50, -90, 67, 9]
low = 0
high = len(list1) -1
while low < high:
    list1[low], list1[high] = list1[high], list1[low]
    low += 1
    high -= 1
    
    
print(list1)
#

#REverse a half of of the list
list1 = [10, 20, 30, 50, -90, 67, 9]
low = 0
high = (len(list1) -1) //2
while low < high:
    list1[low], list1[high] = list1[high], list1[low]
    low += 1
    high -= 1
    
    
print(list1)



    
    
