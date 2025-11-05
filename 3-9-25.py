 #Decarator=> adding addtional functionalities to exsting function
 
# def exapmple_decorator(func):
#     def wrapper():
#         print('checking reqirements')
#         func()
#         print('thank you')
#     return wrapper
# @exapmple_decorator
# def printer():
#      print('print the required  docs')

# printer()






#4 main pillars of oops
#I, P, A, E


#INHERITANCE
class calculator:#parent class or  super class
    def add(self,a,b):
        print(a+b)
        
    def sub(self,a,b):
        print(a-b)
        
class AdvCalculator (calculator):#child classs or sub clas
    def floor_div(self,a):
        return a//2

clc1=calculator()
clc1.floor_div()


adv1=AdvCalculator()
adv1.add(4,7)

#Types of Inheritance
#single
#Multilevel
#multiple
#hierr...
#Hybrid