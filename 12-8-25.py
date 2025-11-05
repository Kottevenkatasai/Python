# num1=8
# for i in range(2,num1):
#     if num1%i==0:
#         print('not  a prime  number')
#         break


# def check_even(num1):
#     if num1%2==0:
#         return True
#     else:
#         return False


def check_prime(in_num):
    if in_num<=1:
        return 'not a prime'
    for i in range(2,in_num):
        if in_num%1==0:
            return 'not a prime'
    return 'prime'






