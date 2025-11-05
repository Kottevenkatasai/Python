#logical operators: and, or, not
print(True and True)
print(False and True)
print(False and False)
print(True and (True and (True and (False and (True and False)))))
#and
print(5 and 3)
print(0 and 2)
print('' and 'babu')

#or
print(True or False)
print(False or False)
print(True or (False and False and True and False ))
print(0 or 2)
print(3 or -5)
print(-5 or 0)
print([]or '')

#not
# false->True
# true->False
print(not True)
print(not False)

#Bitwise operators
print(5 & 7)
print(9 & 3 )
print(bin(11))
print(oct(11))
print(hex(11))
print(22 & 11)
#bitwise or
print(22|11)

#bitwise xor
print(22^8)