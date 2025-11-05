n = 5
for i in range(n):
    one_visiteddd = False
    start = i + 1
    for sp in range(2* (n - i - 1)):
        print(' ', end='')
    for j in range(2*i + 1):
        print(start, end=' ')
        if start == 1:
            one_visiteddd = True
            if one_visiteddd == False:
                start -= 1
            else:
                start -=1
 
 
        
    print()
    


n = 5
for i in range(n):
    start = 1
    for sp in range(n - i - 1):
        print(' ',end='')
    for j in range(n):
        if i >= j:
            print(start, end=' ')
            start = start* (i - j ) // (j + 1)
    print()
    

n = 7
for i in range(n):
    start = 1
    for j in range(n):
        print(start,end= ' ')
        start += 1
    print()
    
    




n = 7
for i in range(n):
    start = 65
    for j in range(n):
        print(chr(start),end= ' ')
        start += 1
    print()
    
    
print(chr(65))
print(ord('W'))