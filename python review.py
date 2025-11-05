#armstrong number
# num=int(input('enter a number'))
# sum=0
# temp=num
# while num>0:
#     rem=num%10
#     sum+=rem**3
#     num=num//10
# if temp==sum:
#     print('armstrong')
# else:
#     print('not') 
    
    
#perfect number
# num=int(input('enter a number'))
# sum=0
# for i in range(1,num):
#     if num%1==0:
#         sum+=i
# if sum==num:
#     print('perfect')
# else:
#     print('not perfect')



#Special char from email
# email=input('enter an emai')
# spc_char=""
# for ch in email:
#     if not ch.isalnum() and ch not in ['@','.']:
#         spc_char+=ch
# if spc_char:
#     print('special char found')
# else:
#     print('not found')
    


#pattren printing -Chess board
# n=int(input('enter a num'))
# for i in range(1,n+1):
#     for j in range(n):
#         if (i+j)%2==0:
#             print('B',end="")
#         else:
#             print('W',end="")
#     print()
    
    
# def check_sum(a,b):
#     return a+b
# val=check_sum(5,9)
# print(val)


# def check_mul(a,b):
#     print(a*b)
# check_mul(5,7)

#right angle triangle pattern
# n=4
# for i in range(1,n+1):
#     print('*' *i)
    
    
#
# n=5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print('*', end="")
#     print()
    
    
#inverted right angle triangle pattern
# n=5
# for i in range(n,0,-1):
#     print('*' *i)
    
    
# n=5
# for i in range(1,n+1):
#     print(" "*(n-i)+"* "*i)
    
    
# n=5
# for i in range(n,0,-1):
#     print(" "*(n-i)+"* "*i)


# n=5
# for i in range(1,n+1):
#     print(" "*(n-i)+"* "*i)
#     for j in range(n,0,-1):

#      print(" "*(n-j)+"* "*j)
    
    
    
    
    
    
    
    
    
    
    
    
    
    
# n=9
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print("*",end="")
#     print()  
    
# n=5
# for i in range(1,n+1):
#     print(" "'*'*i)
    
    
# n=5
# for i in range(n,0,-1):
#     print(" "'*'*i)
    










# n=7
# for i in range(1,n+1):
#     print(" "*(n-i)+"* "*i)
    
    

# num1,num2=0,1
# n=10
# for i in range(1,n+1):
#     third_num=num1+num2
#     print(num1)
#     num1=num2
#     num2=third_num



# rows = 5
# # # Upper pyramid
# for i in range(1, rows+1):
#     print(" " * (rows-i), end="")
#     print("* " * i)

# # Lower inverted pyramid
# for i in range(rows-1, 0, -1):
#     print(" " * (rows-i), end="")
#     print("* " * i)





#PYRAMIDS
# n=6
# for i in range(1,n+1):
#     print(" "*(n-i)+"* "*i)
# for i in range(n,0,-1):
#     print(" "*(n-i)+"* "*i)
    
# #RIGHT ANGLE TRIANGLE
# n=9
# for i in range(1,n+1):
#     print(" ""*"*i)
    

# #INVERTED RIGHT ANGLE TRI
# n=5
# for i in range(n,0,-1):
#     print(" ""*"*i)
 
 
#  #SQUARE PATTERN
# n=6
# for i in range(1,n+1):
#     for j in range(1,n):
#         print("*",end="")
#     print()


# #CHESS BOARD
# n=5
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         if (i+j)%2==0:
#             print('B',end=" ")
#         else:
#             print('W',end=" ")
#     print()

# #Special char from email
# email=input('enter an email')
# spec_char=" "
# for ch in email:
#     if not ch.isalnum() and ch not in ['@','.']:
#         spec_char+=ch
# if spec_char:
#     print('found')
# else:
#     print('not found')
    


# #INCREASING NUMBER PATTERN  pyramid
# n=5
# for i in range(1,n+1):
#     print(" "*(n-i),end=" ")
#     for j in range(1,i+1):
#          print(j,end=" ")
#     print()


#DECREASING NUMBER PATTERN   pyramid
# n=5
# for i in range(n,0,-1):
#     print(" "*(n-i),end=" ")
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()


#NUMBERS RIGHT ANGLE TRI
# n=5
# for i in range(1,n+1):
#     print(" ",end=" ")
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()




#Increasing alphabets alphabet patterns
# n=5
# for i in range(65,65+n):
#     for j in range(65,i+1):
#         print(chr(j),end=" ")
#     print()
        
#HALLOW SQUARE
# n=5
# for i in range(n):
#     for j in range(n):
#         if i==0 or i==n-1 or j==0 or j==n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# for n in range(1,9): 
#  for i in range(1,11):
#     print(n,'x',i,'=',n*i)


    
def is_prime(n): 
     if n<2: 
         return False 
     for i in range(2,int(n**0.5)+1):
         if n%i==0: 
             return False
     return
True
is_prime(5)
print(is_prime)