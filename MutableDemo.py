# Most of the things in Python are mutable except tuple, string, integer, float, boolean. You can make an object
# ... immutable without changing the property of the class


a = 'Hello'
b = a # You are changing the existing name not the value

print (id(a))
print (id(b))

a += "world"

print (id(a))
print (id(b))