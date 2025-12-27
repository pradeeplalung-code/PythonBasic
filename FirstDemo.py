
###########Short key in Pycharm###############
# For commenting ctrl + /
##############################################
#f-string allows us to embed variables inside of the strings
##############################################
print("Hello adasddas fsff")

# This is my first program

a = 3
Str = "Hello String"
print(Str)

# Code indentation prompt
b, c, d = 5, 6.4, "Python" # tuple assignment, Tuple is by default sequence in python

# print("Value is ")

# If you want to concatenate two data types of variables, Say String and Integer. Need to use 'format'

print("{} {}".format("Value of b is :", b))

# How to check what data type of variable assigned to

print(type(b))
print(type(c))

print(type(d))

# Data type in python https://www.journaldev.com/14036/python-data-types
#  5 Python Data Types
# 1.1 Python Data Type – Numeric (Sub data type int, long,float, complex)
# 1.2 Python Data Type – String
# 1.3 Python Data Type – List
# 1.4 Python Data Type – Tuple
# 1.5 Dictionary

# LIST[] - You can pass different data type in Python
values = [1, 2.7, "pradeep", 4.891,"Last_Index_Value"]
print(values[0], values[3])
# LIST - [-1] refer to last index
print(values[-1])

# List - Print a range
print(values[0:4])
# List - Insert a value in the list

values.insert(3, "Lalung")
print(values)

# List - Insert a value at the end

values.append("End_Value")
print(values)
# List - Update a value
values[2] = "PRADEEP"
# List - Delete a value
del values[0]
print(values)

# Tuple() - it exactly same as LIST, but in TUPLE you can't change LIST existing behavior
# Like : insert, update & Delete etc
# for LIST, values are captured by square bracket [] and for TUPLE is round bracket ()

val = (1, 2, 4, "PRADEEP1")
print(val)
print(val[3])

# Dictionary{} : Key value pair and captured within curly brackets {}
dic = {1: "String", 2: 5, "age": "Your_age"}

print(dic["age"])

# Dictionary{} - Dynamically created dictionary
# empty dictionary
dict= {}
dict["First Name"] = "Pradeep"
dict["Last Name"] = "Lalung"
print(dict)



