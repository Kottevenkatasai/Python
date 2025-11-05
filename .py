# pattren printing -Chess board
# n=int(input('enter a num'))
# for i in range(1,n+1):
#     for j in range(n):
#         if (i+j)%2==0:
#             print('B',end="")
#         else:
#             print('W',end="")
#     print()
    
    
    
    
# n=5
# for i in range(1,n+1):
#     print("*"*i)
    
# n=5
# for i in range(n,0,-1):
#     print("*"*i)
    
# email=input('enter an email')
# spe_char=""
# for ch in email:
#     if not ch.isalnum() and ch not in ['@','.']:
#         spe_char+=ch
# if spe_char==ch:
#     print('found')
# else:
#     print('not found')
    
    
    
# n=5
# for i in range(1,n+1):
#     print(" "*(n-i)+"* "*i)
    
# for i in range(n,0,-1):
#     print(" "*(n-i)+"* "*i)

# n=6
# for i in range(1,n+1):
#     for j in range(1,n+1):
#         print("*",end="")
#     print() 
    


# n=int(input("enter a number"))
# for i in range(1, n+1):
#     print(" " * (n-i), end=" ")   # spaces
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()
# for i in range(n,0,-1):
#     print(" " * (n-i), end=" ")   # spaces
#     for j in range(1, i+1):
#         print(j, end=" ")
#     print()









# def maxl(s):
#     count = 0
#     i = 0
#     while i < len(s) - 1:
#         if (s[i] == 'h' and s[i+1] == 'c') or (s[i] == 'c' and s[i+1] == 'h'):
#             count += 2
#             i += 2
#         else:
#             i += 1
#     return count

# s = input().strip()
# print(maxl(s))

def maxl(s):
    i = 0
    while i < len(s) - 1:
        if (s[i] == 'h' and s[i+1] == 'c') or (s[i] == 'c' and s[i+1] == 'h'):
            return 2   # return 2 when the first pair is found
        i += 1
    return 0   # return 0 if no pair found

s = input().strip()
print(maxl(s))

