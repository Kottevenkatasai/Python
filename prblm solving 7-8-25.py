# n=100
# for i in range(1,n+1):
#     if i&1==0:
#      print(i)
 

# start=1
# while start <=100:
#     if start%2==0:
       
#      print(start)
#      start+=1



#sum of natural numbers

# n=57
# sum=0
# for i in range(1,n+1):
#     sum=sum+i
#     # print(sum)

# print(sum)


# print((n*(n+1))/2)


# start=1
# sum=0

# while start<=57:
#     sum =sum+start
#     start+=1
# print(sum) 





#write a program that keeps asking the user to enter until they enter a negative number.using while loop

# num=0
# while num>=0:
#     num=int(input('enter a number'))
# print()



while True:
    ip_num=float(input('enter a positive number'))
    if ip_num<=0:
        print('negative number entered')
        break
