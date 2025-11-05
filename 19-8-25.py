# #Reduce
# # reduce(function, iterable,)
# from functools import reduce
# reduce(lambda a,b: a+b,[1,2,3,4,5,67,8,9])
# print(reduce(lambda a,b: b if b<a else a,[1,2,3,4,5,67,8,9]))
# print(reduce(lambda a,b: a if a>b else b,[1,2,3,4,5,67,8,9]))





# #Febnocci series
# # f(n)=f(n-1)+f(n-2)
# # method 1
# num1,num2=0,1
# n=10
# for i in range(1,n+1):
#     third_num=num1+num2
#     print(num1)
#     num1=num2
#     num2=third_num
    

# # method2
# num1,num2=0,1
# n=10
# for i in range(n):
#     print(num1)
#     num1,num2=num2,num1+num2
    
    
# # method 3
# num1,num2=0,1
# n=10
# for i in range(n):
#     print(num1)
#     num1=num2
#     num2=num1+num2
    
    
    
#Armstrong NUmber
# num=int(input('enter a number'))
# n=len(str(num))
# sum_of_powers = 0
# temp = num
# while temp > 0:
#     digit = temp % 10              
#     sum_of_powers += digit ** n   
#     temp //= 10                    
# if num == sum_of_powers:
#     print(num, "is an Armstrong number")
# else:
#     print(num, "is not an Armstrong number")


num = int(input("Enter a number: "))
print("Armstrong" if num == sum(int(d)**len(str(num)) for d in str(num)) else "Not Armstrong")





num = int(input("Enter a number: "))
power = len(str(num))
total = sum(int(digit) ** power for digit in str(num))
if num == total: 
    print(num, "is an Armstrong number")
else:
    print(num, "is not an Armstrong number")
