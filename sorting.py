#Sorting
#BUBBLE SORT
# list1 =  [10, -3, 700, 45, 23, 100, -30]

# for  j in range(0, len(list1) -1 ):

#     for i in range(0, len(list1) -1 -j): #j = no compare for sorted elements
#      if list1[i] > list1[i+1]:
#         list1[i], list1[i+1] = list1[i+1], list1[i]
        
#     print(list1)  
    
    
    
    
    
    
 #BUBBLE SORT ALMOST SORTED LIST   
# list1 = [-3, -300, 10, 23, 45, 100, 700]
# for  j in range(0, len(list1) -1 ):
#     flag = False

#     for i in range(0, len(list1) -1 ):
#      if list1[i] > list1[i+1]:
#          flag = True
#          list1[i], list1[i+1] = list1[i+1], list1[i]
#     if flag == False:
#         break
        
#     print(list1)
    
    
#LINEAR SEARCH
# list1 =  [10, -3, 700, 45, 23, 100, -30] 

# search_elem = -3
# flag = True
# for i in range(0, len(list1)):   
#     if list1[i] == search_elem:
#         print(i)
#         flag = False
#         break
# if flag == True:
#     print('not found')
    
    
    
    
    
    
    
    
    
# def linear_search(list1, search_elem):
#     for i in range(len(list1)):
#         if list1[i] == search_elem:
#             return i
        
#     return False

    
     
     
     
     
     
     
     
         
       
# list1 = [1, 78, 5, 6, 90, -40, 8]


# for j in range(0,len(list1) -1 ):
#     for i in range(0, len(list1)-1 -j):
#         if list1[i] > list1[i+1]:
#          list1[i], list1[i+1] = list1[i+1], list1[i]
#     print(list1)
    
    
    
# list2 = [-3, -300, 10, 23, 45, 100, 700]

# for j in range(0, len(list2)-1):
#     flag = False
#     for i in range(0, len(list2)-1):
#      if list2[i] > list2[i+1]:
#          flag = True
#          list2[i], list2[i+1] = list2[i+1], list2[i]
#     if flag == False:
#         break
#     print(list2)
                
# list1 = [-3, -300, 10, 23, 45, 100, 700]
# for  j in range(0, len(list1) -1 ):
#     flag = False
#     for i in range(0, len(list1) -1 ):
#      if list1[i] > list1[i+1]:
#          flag = True
#          list1[i], list1[i+1] = list1[i+1], list1[i]
#     if flag == False:
#         break
        
#     print(list1)
    
    
    
    
    
    
# list1 = ('sainaidu')
# for  j in range(0, len(list1) -1 ):
#     flag = False
#     for i in range(0, len(list1) -1 ):
#      if len(list1[i]) > len(list1[i+1]):
#          flag = True
#          list1[i], list1[i+1] = list1[i+1], list1[i]
#     if flag == False:
#         break
        
#     print(list1)
    
    
    
    


#BINARY SEARCH=> it works on only sorted data 

list1 = [-300, -3, 10, 23, 45, 100, 700]
search_ele = -300
low = 0
high = len(list1)-1
flag = True

while low <=high: 
    mid = (low + high) // 2
    if list1[mid] == search_ele:
        print(mid,'Elememt found')
        flag = False
        break
    elif list1[mid] > search_ele:
        high = mid -1
    else: 
        low = mid + 1
if flag == True:
    print('not found')
        
        
        
        
#Time complexityyyyyyyyy


n = 10
sum = 0
for i in range(1, n + 1):
    sum +=1  
print(n * (n+1)//2)