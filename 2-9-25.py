class calculator:
    def __init__(self, id1, mfg_date1, mrp1):
        self.id=id1
        self.mfg_date=mfg_date1
        self.mrp=mrp1
        print('object is created')
    # def add(self,a,b):
    #     print(a+b)
        
    def introduce(self):
        print(self.id, self.mfg_date, self.mrp)
# clc1=calculator()
# clc2=calculator()
# clc2.add(2,5)
# clc1.introduce()
# clc2.introduce() 
clc1=calculator(2,'2-sept',169)
clc1.introduce()
