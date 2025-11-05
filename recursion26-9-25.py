#Recursion

# count = 0
# def example():
#     global count
#     if count >= 5:
#         return 
#     count += 1
#     print(count)
#     example()
# example()





def sample_funcction(n):
    if n <= 1:
        return
    print(n)
    sample_funcction(n-1)
    print(n)
   
    
sample_funcction(10)



#Factorial of a number 

#5 factorial => 120 +> 5 * 4!
#4! => 4 * 3!
#3! => 3 * 2!
#2! => 2 * 1!
#1! => directly return 1









def fact(n):
    if n == 1:
        return 1
    
    prev_val =  fact(n-1)
    return n * prev_val

print(fact(5))