# def simple_cal(num1=10,num2):
#     print(num1+num2)
#     print(num1-num2)
#     print(num1*num2)

# simple_cal(2)


# def sum(a,b):
#     print(a+b)
# def sum(a,b,c):
#         print(a+b+c)
# def sum(a,b,c,d):
#             print(a+b+c+d)
# sum(4,5)
# sum(4,6,7)
# sum(7,3,56,7)


def sum(a,*b):
        temp=a
        for i in b:
                temp=temp+i
        print(temp)

sum(2,3)
sum(2,4,6,6,12)
sum(4+34567+345+12+98+4+34567876543234567)
        
