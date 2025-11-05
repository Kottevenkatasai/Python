#Polymorphims =>
# types -- method overloading, method overriding and operator overloading
 
 
#Method overloading
# def add(a,b):
#     return a+b

# def add(a,b,c):
#     return a+ b+ c


# add(2,4)
# add(4,5,6)




def add(*b):
    return sum(b)

print(add(2))
print(add(3,4,5))


#Operator overloading
2 + 3
'2' + '3'
[1,2] + [3,4]


2 & 3
{1, 2} & {3, 4}



class marks:
    def __init__(self, so_marks, math_marks):
        self.so_marks=so_marks
        self.math_marks= math_marks
    def __add__(self,other):
        print(self.so_marks + other.so_marks)
        print(self.math_marks + other.math_marks)
        
m1=marks(90,32)
m2=marks(34,98)
m1+m2