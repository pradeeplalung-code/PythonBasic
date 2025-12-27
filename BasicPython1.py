############# Python Casting ##################################################################################################


# int() - constructs an integer number from an integer literal, a float literal (by rounding down to the previous whole number), or a string literal (providing the string represents a whole number)
# float() - constructs a float number from an integer literal, a float literal or a string literal (providing the string represents a float or an integer)
# str() - constructs a string from a wide variety of data types, including strings, integer literals and float literals
a = "1234"
b = type(a)
print(b)
c = int(a) # cast to integer primitive type
x = type(b)
#print (type(b))
c = float(c) # cast to float primitive type
d = type(c)
f = str(c)
y = type(f)

print(f"{a} is {b} is {c}, {d} and {f} is {y}")


############ Collection ######################################################################################################


# A LIST can have duplicate values and in order and can modify a LIST (Mutable),so you can ADD(Append) and REMOVE element in LIST
l = ["Bob","Rolf","Anne","Bob"]
# A TUPLE can have duplicate values and in order and can't be modified (Immutable), so you can't ADD and REMOVE element in TUPLE
t = ("Bob","Rolf","Anne","Bob")
# A SET can't have duplicate values and can't in order and can be modified (Mutable), so you can ADD and REMOVE element in SET
s = {"Bob","Rolf","Anne"}

# You can access individual elements of a LIST or a TUPLE by using subscript notation e.g l[0] or t[2]

print(l[1])
print(t[2])
#print(s[2]) # Error message - You can't do it as will get TypeError 'set' object is not subscriptable
print(f"LIST before update : {l}")
l[0] = "John"# You can update and specific element in LIST
print(f"LIST after update : {l}")
#t[0] = "Smith" # TypeError: TUPLE object does not support item assignment

l.append("NewNameAppend") # add element after last element of the list
print(f" After list is appended with a new name : {l}")
l.append("NewNameAppend") # add element after last element of the list
l.remove("Anne")
l.reverse()
print(f" Remove element from the list: {l}")
print(f" Reverse list: {l}")

s.add("Brad")
print(f" After adding a element in a SET : {s}")
s.remove("Bob")
print(f" After removing a element in a SET : {s}")


# Dictionary
d = {"name":"pradeep", "slang":"kela"}
print(f"Dictionary before modification {d}")
d["name"] = "Lalung"
print(f"Dictionary after modification {d}")



####################################################################################################################


square_feet_input = int(input("Enter a value :"))
square_metres = square_feet_input /10.8
print(f"{square_feet_input } square feet is {square_metres} square metres.")
### ':.3f' take only 3 decimal places ###
print(f"{square_feet_input } square feet is {square_metres :.3f} square metres.")


#####################################################################################################################