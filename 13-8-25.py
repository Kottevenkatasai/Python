#FUNCTIONS SCOPE

# num1=10
# def check_function():
#     num2=20
#     print(num1)
#     print(num2)
    
# check_function()
# print(num1)
# print(num2)


#GLOBAL SCOPE
#we can use  in anywhere after decleration
# num1=10
# def check_function():
#     num2=20
#     print(num1)
#     print(num2)
    
# check_function()
# print(num1)

#LOCAL SCOPE
#We can use only inside the function
# def check_function():
#     num=20
#     print(num)
# check_function()

#ENCLOSED SCOPE
# def outer_function():
#     str1='good mrng'
#     def inner_function():
#         print(str1)
        
#     inner_function()
# outer_function()

#BUILTIN SCOPE


#GLOBAL SHADOWING
# num1=10
# def check_fun():
#     num1=20
#     print(num1)
    
# check_fun()
# print(num1)



username='kalyan babu'
def first_fun():
    username='ramcharan'
    def second_fun():
        username='varun tej'
        print(username)
    second_fun()
    print(username)
first_fun()
print(username)



num1=10
def check_function():
    global num1
    num1=20
    print(num1)
check_function()
print(num1)



num1=10
def check_function():
    num1=20
    globals()['num1']=30
    print(num1)
check_function()
print(num1)