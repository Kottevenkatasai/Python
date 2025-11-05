#ENCLOSED SCOPE
# def firs_fun():
#     num1=30
#     def sec_fun():
#         nonlocal num1
#         num1=45
#         print(num1)
#     sec_fun()
#     print(num1)
# firs_fun()

#PRIME NUMBERS
# num=10
    
# count=0
# for i in range(1,num+1):
#     if num%i==0:
#         count+=1
# if count==2:
#     print('prime')
# else:
#     print('not prime')
    
    
def check_prime(in_num):
    if in_num<=1:
        return 'not a prime'
    for i in range(2,in_num//2+1):
        if in_num%i==0:
            return 'not a prime'
        else: 
            return 'prime'

