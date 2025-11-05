#Encapculation
# class User:
#     def __init__(self,username , password, balance):
#         self.username=username
#         self.password=password
#         self.balance=balance
    
#     def get_username(self):
#         return self.username
    
#     def get_balanace(self):
#         return self.balance
#     def set_balance(self,new_value):
#         if new_value< -5000:
#             return 'invalid balance'
        
#         self.balance= new_value
        
# us1=User('alwaysramcharan', 'klinkara')
# print(us1.username)
# username=us1.get_username()
# us1.username='kalyan babu'






class User:
    def __init__(self,username , password, balance):
        
              self.username=username
              self.password=password
              self.balance=balance
              print('object is created')
    def __del__(self):
        print('objecet is deleted')
              
US1=User('k','p',500)
US2=User('k','p',500)
US3=User('k','p',500)
US4=User('k','p',500)

for i in range(1,100):
    print('hiiiii')

del US1






#DUNDER METHODS 
#__init__()
#__del__()
#__add__() 