"""STRING:IT IS FUNDAMENTAL data type,anything we write inside '',"" is nothing but a string
syntax:variable name='string value' """
indexing: it is a process of accessing individual character from a string using its index value.
s='Instagram'
print(s)
print(type(s))
print(s[5])
print(s[-1])
print(s[3])
print("Length of the string is:",len(s))
print("s[-1]=",s[-1])
# print(s[12]) #IndexError: string index out of range

# TASK:1.ACCEPT any string from console 
# a.display length of that String
# b.display 1st and last index of string
# c.accept any index from juser and display character present at that index.

# a.display length of that String
str1=input("Enter a string:") 
print("Length of the string is:",len(str1))

# b.display 1st and last index of string
print(str1[0])
print(len(str1)-1)
# c.accept any index from user and display character present at that index.
index=int(input("Enter an index:"))
print("The character present at index",index,"is:",str1[index])




