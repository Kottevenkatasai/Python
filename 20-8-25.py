#Armstrong Number
# num1=int(input('enter a number'))
# temp=num1
# sum=0
# while num1>0:
#     rem=num1%10
#     sum+=rem**3
#     num1=num1//10
# if temp==sum:
#     print('armstrong')
# else:
#     print('not') 





for num in range(100, 2001):   # range is 100 to 2000
    # Convert number to string to easily get digits
    digits = str(num)
    power = len(digits)  # number of digits
    total = sum(int(digit) ** power for digit in digits)

    if num == total:
        print(num)