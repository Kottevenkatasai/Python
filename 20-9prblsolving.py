# l = [ 1, 2, 3, 1, 3, 5, 6, 5, 7, 8, 9]
# u = []
# d = []
# for i in l:
#     if l.count(i) > i and i not in d:
#         d.append(i)
#     elif l.count(i) == 1:
#         u.append(i)
        
# print(u)
# print(d) 



#SUBSET NOTSUBSET
# arr1 = [1, 3, 4, 5, 2, 0]
# arr2 = [2, 4, 3, 1, 7, 5, 15, 0 ]
# c = 0
# for i in arr1:
#     if i in arr2:
#         c = c + 1
# if c == len(arr1):
#         print('Subset')
# else:
#         print('Not a subset')
        


#SUM OF DIGITS
l = [202, 63, 203, 409]
result = []  
for i in l:
    s = 0
    n = i
    while n > 0:
        r = n % 10
        s = s + r
        n = n // 10
    result.append(s)
print(result)
