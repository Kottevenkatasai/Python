#Lambda Functions=>Anonymous one line functions in python are called lambda functions


exam_fun= lambda a,b: a+b
print(exam_fun(4,6))


lam1=lambda a: a**2
print(lam1(9))


lam2=lambda : 'hello guru'
print(lam2())


#why lambda functions
#simplicity
#map, filter and reduce

#map
# map(function,iterable)
def square(x):
    return x**2
def check_even(x):
    return x%2==0

print(list(map(square,[1,3,2,4,5,])))
print(list(map(check_even  ,[1,3,2,4,5,])))
print(list(map(lambda x:x**3,[1,3,2,4,5,])))
print(list(map(lambda x:(x%7==0 or x%8==0),[1,3,2,4,5,66,64,49])))

#Filter
#filter(function, iterable)
print(set(filter(lambda x: x%2==0,[1,2,4,55,6,88,96,93])))