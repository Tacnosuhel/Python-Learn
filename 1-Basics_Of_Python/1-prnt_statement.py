print("hello",end='_')
print("World")

print("Suhel","ek","Accha","Ladka","Hai")

print("Suhel","ek","Accha","Ladka","Hai",sep="->")


# spacial syntax
# a=5;b=10;c=15
# a , b , c = 5,10,15
a=b=c=0
print(a , b , c)

# a, b = (1, 2, 3)
# print(a, b) # its give error so many values 

a, b , *other = (1, 2, 3,4)
print(a, b)
print(other)

# check keyword
import keyword
print(f"Total Keyword in Python {len(keyword.kwlist)}")

