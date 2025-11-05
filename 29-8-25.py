# reversing a number
# num1=1542
# temp=num1
# rev_num=0
# while num1>0:
#     digit=num1%10
#     rev_num=rev_num*10+digit
#     # print(digit)
#     num1=num1//10
# print(rev_num)
# if rev_num==temp:
#     print('')
    
    
#Reversing  only the prime numbers      
num1=1542
temp=num1
rev_num=0
while num1>0:
    digit=num1%10
    if digit%2==0:
     rev_num=rev_num*10+digit
    # print(digit)
    num1=num1//10
print(rev_num)




#SWAPPING
num1=10
num2=20
#M1
# num1,num2=num2,num1


#M2
# temp=num2
# num2=num1
# num1=temp
# print(num1,num2)                         

#M3

num1=10
num2=20
num1=num1+num2
num2=num1-num2
num1=num1-num2
print(num1,num2)


#M4 -XOR properties
#1 
x=5
print(x^x)


print(x^0)


num1=10
num2=20
num1=num1^num2
num2=num1^num2
num1=num1^num2



#PERFECT NUMBER OR NOT
#6 =>sum(1,2,3)=6
