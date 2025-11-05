#String method
# str1='goood morning'
# print(str1[10:6])
# str1[5]

# str2=' happpy '
# print(str2 * 5)


# text="          hello, Guru           "
# print(text.strip())
# print(text)



# str= ' JAII shivaaaa !12345'
# print(str.lower())
# print(str)


# str4=' hello GUUUuru '
# print(str4.upper())
# print(str4.swapcase())

#Find
# str1='good morning'
# print(str1.find('ing'))
# str1.find('bad')
# str1.find('morn')
# print(str1.find('o',5,10))


#Replace
str1='good morning'
print(str1.replace('good','bad'))
print(str1)

#Starts with
str1='goodgood  morning'
print(str1.startswith('good'))


#endswiht
str1='goodgood  morning'
print(str1.endswith('gnin'))


#Count
str1='gooodgoodgood'
print(str1.count('g'))


#Split
s1='a,b,c,,d,c,,,,,'
print(s1.split('c'))


input_strs=input('enter all 3 nums incsv').split(',')
print(input_strs)