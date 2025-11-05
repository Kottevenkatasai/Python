#BINARY SEARCH
list = [10, 0, 29, 30, 38, 46, 55, 98, 99]
search_ele = 98
low = 0
high = len(list) -1
flag = True

while low <= high:
    mid = (low + high) // 2
    if list[mid] == search_ele:
        print(mid, 'Elment found')
        flag = False
        break
    elif list[mid] < search_ele:
        low = mid + 1
    else:
        high = mid - 1
        
if flag == True:
    print('Not found')
            
            
            
#BUBBLE SORT
list = [1, -98, -6, 0, 7, 14, 78, 43, 56, 73, 90]
for j in range(0, len(list) -1):
    for i in range(0, len(list) -1):
        if list[i] > list[i + 1]:
            list[i], list[i + 1] = list[i + 1], list[i]
    print(list)
    
    
    
    
    
    
    
#LINEAR SEARCH
list = [-90, 62, 11, 18, 22, 67, 0, 56, 17]
search = 223
flag = True
for i in range(0, len(list) -1):
    if list[i] == search:
        print(i,'Found')
        flag = False
        break
if flag == True:
        print('Not Found')
        
    
            