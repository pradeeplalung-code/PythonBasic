a = [] # you have assigned an object or value to variable name called 'a'
b = a # you have variable name called 'a' assigned to a variable name called 'b', so variable 'b' get the object of 'a'

# If you can change the values of the variable name assigned to it, then it is called mutable,
# ... if you can't it is called immutable
c = a.append(46)
d = a.append(55)
print(id(a))
print(a)
print(id(b))
print(a)



c ="hello"
d = c

print(id(c))
print(id(d))