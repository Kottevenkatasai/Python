#Sum of 2 largest elements among 3  #WIPRO

#M1
# a, b, c = 55, 2, 98
# if a >= b and a >= c:   
#     if b >= c:
#         print("Sum =", a + b)
#     else:
#         print("Sum =", a + c)

# elif b >= a and b >= c:  
#     if a >= c:
#         print("Sum =", b + a)
#     else:
#         print("Sum =", b + c)

# else:  
#     if a >= b:
#         print("Sum =", c + a)
#     else:
#         print("Sum =", c + b)






#M2
# a, b, c = map(int,input().split())
# sum = a + b

# if a + c > sum:
#     sum = a + c

# if b + c > sum:
#     sum = b + c

# print("Sum =", sum)




#Rotation of amatrix
#M1
m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]

# n = len(m)
# rotated = [[0] * n for _ in range(n)]

# for i in range(n):
#     for j in range(n):
#         rotated[j][n - 1 - i] = m[i][j]
# for row in rotated:
#     print(row)


#M2
for i in range(len(m)): #0 1 2
    for j in range(len(m)-1, -1, -1): #2 1 0
        print(m[j][i], end= " ")
    print()
    
    

a, b, c = map(int,input().split())
print(a + b + c)




#INPUTS
integer_1  = int(input())
floatt = float(input())
string = input()
a, b, c = map(int,input().split())
listt = list(map(int,input().split()))