#keyword orbitary argument

# def connect_to_db(**kargs):
#     print(kargs)
# connect_to_db(db_loc='localhost:300', db_pool='2345',db_port='3300',db_password='2243')





# def add(a,b):
#     print(a+b)
# add(2,5)

# def add2(a,b):
#     return(a+b)
# result=add2(2,5)
# print(result)
# print(result*5)






def even_odd(a):
    if a%2==0:
        return 'even'
    else:
        return 'odd'
    

result=even_odd(27)
print(result)

        
def simple_cal(a,b):
    return a+b,a-b,a*b
r1=simple_cal(4,9)
print(r1)
print(type(r1))