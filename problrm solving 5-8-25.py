#POSITIVE OR NEGATIVE

# def check_num(num):
#     if num>0:
#         print('positive')
#     else:
#         if num==0:
#             print('zero')
#         else:
#             print('negative')

# num_input=int(input('enter input'))
# check_num(num_input)


#EVEN OR ODD
# def even_odd(num1):
#     if num1%2==0:
#         print('even')
#     else:
#         print('odd')
# even_odd(7)



#AGE
# def person_eligible(age):
#     res= 'vote' if age >=18 else 'not eligible for vote'
#     print(res)

# person_eligible(10)




#greatest of two numbers
# def check_grestest(num1,num2):
#     # return num1 if num1>num2 else num2
#     return num1 if num1>num2 else 'both are equal ' if num1==num2 else num2
# print(check_grestest(6,6))


#simple ca;lculator
# def simple_cal(a,b):
#     print(a+b)
#     print(a-b)
#     print(a*b)
#     if a!=0:
#         print(a%b)

# simple_cal(0,4)


def simple_cal(a,b,op):
    if op=='+' or op=='add'  :
        print(a+b)

    elif op=='-'  or op=='sub':
        print(a-b)
    elif op=='*' or op=='mul':
        print(a*b)
    elif op=='/' or op=='div':
        print(a/b) if a!=0 else print('not possoble')


n1=float(input('enter1'))
n2=float(input('enter2'))
op=input('enter operator').lower()
print(op)
simple_cal(n1,n2,op)
    


    