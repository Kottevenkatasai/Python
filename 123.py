n = 7
for i in range(n):
    for sp in range(n - i - 1):
        print(' ',end='')
    for j  in range(n):
            if i >=j:
                print('*',end= ' ')
            else:
                print(' ',end=' ')
    print()
        
        
for i in range(n):
    for sp in range(i):
        print(' ', end='')
    for j in range(n):
        if i <=j:
            print('*', end=' ')
        else:
            print('', end= ' ')
    print()
    
# *           *
# * *       * *
# * * *   * * *
# * * * * * * *
# * * *   * * *
# * *       * *
# *           *
    










