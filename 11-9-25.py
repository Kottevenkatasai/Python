#Abstarct class person

# from abc import ABC
# class Person(ABC):
    
#     def __init__(self, name , age):
#         self.name = name                           
#         self.age = age
        
#     @abstractmethod
#     def get_role(self):
#         pass
    
    
# class Student(Person):
    
#     def __init__(self, student_id name, age):
#         super().__init__(self.name,self.age) 
#         self.student_id= student_id
#         self.enrolled_course= []
        
        
#     def get_role(self):
#         return 'Student'
    
    
# stu1=Student(2, 'Mahesh')



        
    
    
    
    
    
    
    
    
    
class Point:
    def __init__(self, x_pos, y_pos, z_pos):
        self.x_pos= x_pos
        self.y_pos=y_pos
        self.z_pos=z_pos
        
    def __add__(self, other):
        new_x_pos = self.x_pos + other.x_pos
        new_y_pos = self.y_pos + other.y_pos
        new_z_pos = self.x_pos + other.z_pos
        return new_x_pos, new_x_pos, new_z_pos
    
p1=Point(2,3,4)
p2=Point(4,5,7)
print(p1+p2)
        