n = 7
for i in range(n):
    for j in range(n):
        print('*',end=' ')
    print()

#right angle triangle
n = 7
mid = n // 2
for i in range(n):
    for j in range(n):
        if i >=j:
         print('*',end=' ')
        else:
            print(' ', end=' ')
    print()


#Triangle
n = 7
mid = n // 2
for i in range(n):
    for sp in range(n - i - 1):
        print(' ',end='')
    for j in range(n):
        if i >=j:
            print('*',end=' ')
        else:
            print(' ',end=' ')
    print()
            
            
#rhombus pattren
n = 7
for i in range(n):
    for spm in range(i):
        print(' ',end='')
    for j in range(n):
        print('*',end=' ')
    print()


#number triangle
n = 4
# curr = 1
for i  in range(n):
    curr = 1
    # for sp in range(n - i - 1):
    #     print(' ',end='')
    for j in range(n):
        if i >=j:
            print(curr,end=' ')
            curr += 1
        else:
            print(' ',end=' ')
    print()
    
    
    
    
    
    
    
    
    
n = 7
for i in range(n):
    for j in range(n):
        if (i >= j and (i + j <= n-1) or i <= j and(i + j >= n-1)):
             print('*',end=' ')
        else:
            print(' ',end=' ')
    print()