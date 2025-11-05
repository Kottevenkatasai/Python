#Time complexityyyyyyyyy


n = 10
sum = 0
for i in range(1, n + 1):
    sum +=1  
print(n * (n+1)//2)


n = 10
m = 20
for i in range(1, n+1):
    for j in range(1, m+1):
        print(i + j)
        
#O(m * n)
#O(logn)
#O(nlogn)
#o(n2 logn)



#Spacce complexity

list1 = [10, 20, 30, 40, 50, 60,]


visited = set()
for i in list1:
    if i not in visited:
        print(i, 'First time visited')
        visited.add(i)
    else:
        print(i, 'Already visited')