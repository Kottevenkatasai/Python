# #Inbuilt functions
# #append
# list1=[1,2,3,4]
# list1.append(5)
# print(list1)
# list1.append(9)
# print(list1)
# list1.append([7,8,9])


# #Extend
# list1=[1,2,3,4]
# list1.extend([7,8,9])
# print(list1)
# list1.extend([[7,8,9],90])
# print(list1)






# #Insert(i,element)
# list1=[1,2,3,4]
# list1.insert(2,5)
# print(list1)
# list1.insert(-4,9)
# print(list1)


# #Remove-inbuilt functions
# #1.clear
# list1=[1,2,3,4]
# list1.clear()
# print(list1)

# #2.Pop(i)
# list1=[1,2,3,4]
# res=list1.pop(2)
# print(res)
# print(list1)

# list=[2,3,4.5,8]
# list.remove(4.5)
# print(list)



#counting
# list2=[1,2,3,4.4,5,4.4,4.4,4.4,8,9]
# print(list2.count(4.4))
# for i in range(4):
#     list2.remove(4.4)
    
# print(list2.index(3))




# num=int(input('enteer a number'))
# sum=0
# temp=num
# while num>0:
#     rem=num%10
#     sum+=num**3
#     num=num//10
# if temp==sum:
#     print('arm')
# else:
#     print('not')


# num=int(input('enter number'))
# sum=0
# for i in range(1,num+1):
#     if num%1==0:
#         sum+=i
# if num==sum:
#     print('perfect')
# else:
#     print('not perfect')


# email=input('enter an email')
# special_char=""
# for ch in email:
#     if not ch.isalnum() and ch not in ['@','.']:
#         special_char+=ch
# if special_char:
#     print('found')
# else:
#     print('not found')
    


n=int(input('enter a number'))
for i in range(1,n+1):
    for j in range(1,n+1):
        if (i+j)%2==0:
            print('B',end="")
        else:
            print('W',end="")
    print()