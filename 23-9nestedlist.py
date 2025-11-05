l = [[11, 22, 33], 
     [44, 55, 66], 
     [77, 88, 99]]
# print(l[0][2])
# rows = 3
# cols = 3
# matrix = []
# for i in range(rows):
#     row = []
#     for j in range(cols):
#         row.append(0)
#         matrix.append(row)
#     for row in matrix:
#      print(row)
        

  
# for i in range(len(l)):
#     sum = 0
#     for j in range(len(l)):
#         sum+= l[i][j]

#     print(sum)


for i in range(len(l)):
    for j in range(len(l)):
        if i == j:
            l[i][j] = 0
            
print(l) 