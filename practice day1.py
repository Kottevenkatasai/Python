#TABLES
# for i in range(1,10):
#     for j in range(1,21):
#         print(i,'x',j,'=',i*j)


# num=9
# start=1
# while start<21:
#     print(num,'x',start,'=',num*start)
#     start+=1




#LEAP YEAR OR NOT
# num=int(input('enter a number'))
# if num%4==0 or  num%400==0 and num%100!=0:
#     print('leap year')
# else:
#     print('not leap year') 


#PRIME OR NOT
# num=int(input('enter a num'))
# factor=0
# if factor==2:
#     print('prime')
# else:
#     print('not prime')




# def check_prime(in_num):
#     if in_num<=1:
#         return 'not a prime'
#     for i in range(2,in_num):
#         if in_num%1==0:
#             return 'not a prime'
#     return 'prime'

# print(check_prime(9))





#CLASS ROLL using for loop
# for i in range(1,10):
#     for j in range(1,31):
#         print('CLASS',i,'ROll',j)
        
        
#CLASS ROLL using while loop
# cls=1
# while cls<11:
#     rol=1
#     while rol<16:
#         if cls ==5:
#             continue
#         print('class ',cls,'rollNO',rol)
#         rol+=1
#     cls+=1


#PATTRENS using for loop
# n=int(input('enter a number'))

# for row in range(1,n+1):
#     for cols in range (1,row+1):
#         print('*',end='')
#     print()


#PATTREN using while loop
# n=int(input('enter a number'))
# i=1
# while i<=n:
#     k=1
#     while k <=i:
#         print('*',end='')
#         k+=1 
#     print()
#     i+=1

    
#EVEN OR ODD
# num1=int(input('enter a num'))
# if num1<=0:
#         print('zero') 
#         if num1%2==0:     
#           print('even')
#         else:
#          print('odd')


#POSITIVE OR NEGATIVE
# num=int(input('enter a number'))
# if num>0:
#     print('positive')
# else:
#     if num==0:
#         print('zero')
#     else:
#         print('negative')
   
   
#LENGTH OF STRING

# str=('hello guru')
# print(len(str))
# if len(str)>9:
#     print('strong')
# else:
#     print('weeek')



remaininng_attempts=3
while remaininng_attempts>0:
    user_name='sai naidu'
    password='mr naidu'
    enter_user=input('enter username')
    enter_pass=input('enter password')
    if user_name==enter_user and password==enter_pass:
        print('login syccess')
        break
    else:
        print('incorrect password')
        remaininng_attempts-=1
        
