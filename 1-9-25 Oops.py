#Oops
#Data security, real world application

# calc_company='CASIO'


  
#Class and object
#Class is  a blue print 
#object is a enttiy



#variables and methods
# class Calculator:
#     def add(self,a,b):
#         print(a+b)
#     def sub(self, a,b):
#         print(a-b)
        
#     def describe(self):
#         print(self.id, self.manf_date)
    
#     def dummy(self):
#         print('jaii babu')
        

# clc1=Calculator()
# clc2=Calculator()
# clc3=Calculator()
# clc4=Calculator()
# clc3.add(2,4)
# clc4.sub(6,4)

# clc1.id=1234
# clc1.manf_date='01-sept'
# clc1.mrp=4004

# clc2.manf_date='28-aug'
# clc2.id=4567
# print(clc2.id )
# print(clc2.manf_date)

# clc1.describe()
# clc2.describe()

# clc4.dummy()







#create your own class which can implement all arthm operstions
#create 2 objects for it and call above implmentation methods 
#Add model_num, made_in variable to obj1
#add color and discount to obj 2
#print model_num, made_in, color , discount to both





#Oops concept
#practice
# class car():
#     brand='BMW'
#     color='black'
#     price='20000000'
    
#     def start(self):
#         print('car is starting')

# my_car1=car()
# my_car2=car()

# print(my_car1.brand, my_car2.price)
# my_car1.start()


# class car:
#     brand='tesla'
#     color='red'
#     def start(self):
#         print('car is starting')

# car1=car()
# car2=car()
# print(car1.brand)
# print(car2.color)
# car1.start()



#INSTANCE VARIABLE  __init__():
class student():
    def __init__(self,name,roll):
        self.name=name
        self.roll=roll
    def display(self):
        print(self.name, self.roll)
        
        
s1=student('sai',490)
s2=student('swathi',48)

s1.display()
s2.display()



#CLASS/STATIC VARIABLE




