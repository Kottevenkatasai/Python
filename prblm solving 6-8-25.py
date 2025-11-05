# n1,n2,n3=2,4,5
# if n1>n2 and n1>n3:
#     print(n1)
# elif n2>n1 and n2>n3:
#     print(n2)
# else:
#     print(n3)





# a=int(input('enterr  a input'))
# if a%4==0:
#     print('leapyr')
# else:
#     print('not')






# def check_leap(year):
#     if year<0:
#         return 'invalid'
#     if year%400==0:
#         return 'leap year'
#     elif year%4==0 and year%100!=0:
#         return 'leap year'
    
#     else:
#         return 'not a leap year'
    
# check_leap(2015)





def check_leap(year):
    if (year%400==0) or (year %4==0 and year%100!=0):
        return 'leap year'
    else:
        return 'not leap year'



print(check_leap(2022))











# s1,s2,s3=3,4,5
# if s1+s2>s3 and s1+s3>s2 and s2+s3>s1:
#     print('valid triamgle')




#vowel and consonant or neither
# input_char=input('enter a character')
# def chech_vowel_consonant(char):
#     if len(char) !=1:
#         return 'invalid'
#     if char in['A','E','I','O','U']:
#         print('vowels')
#     else:
#         print('consonant')

# chech_vowel_consonant(input_char)