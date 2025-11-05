#INHERITANCE

#Types of Inheritance
#single
#Multilevel  a->b->c->d
#multiple    a,b->c
#hierr...     single parent multiple child  a->b,c,d
#Hybrid        combination of 




#SINGLE Inheritance






#multilvel
class Vehicle:
    
    def __init__(self,vehicle_id, vehicle_type):
        self.vehicle_id=vehicle_id
        self.vehicle_type=vehicle_type
    def drive(self):
        print('vechicle is in drive mode')

class car(Vehicle):
    def drive(self):
        print('Car  in drive mode')
    
    def brake(self):
        print('Car break applied')
        
# v1=Vehicle()
# v1.drive()

c1=Vehicle(1223,'Anjan')
c1.drive()







#MULtiplee
class Lion:
    pass
    