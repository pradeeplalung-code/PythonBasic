########## Built-in Data Type ##########################################

a = 123
b = 'Hello Python world  !!!'
c = 13.89
d = 0.999
e = True

######### type() function to know type of variable #####################

print(type(a))
print(type(b))
print(type(c))
print(type(d))
print(type(e))


##### Another way to define variables #####
l, m, n = 4, 6.7, "Ayaan"
print(f'{l} {m} {n}')

####### Four Collection ##########
f = [a]  # List
g = (a,)  # tuple
h = {5, 'set'}  # Set
i = {"name": "Pradeep"}  # Dictionary

print(type(f))
print(type(g))
print(type(h))
print(type(i))

####### Simple print #################################################################################

var_num = 5
print('The number/value assigned to the variable is :',
      var_num)  # Output - The number/value assigned to the variable is : 5
######## 'f-strings provide a way to embed expressions inside string literals, using a minimal syntax. #########

j = "'John B'"
k = 24

print(f"I am {j}, and my age is {k} years old.")
######## Template stings with .format(). It is an alternative option of f-string.... but extensively f-string is used #########

name = 'pradeep'
greeting = "Hello, {} {}"  # Template
# string variable call the function format() and pass 'name' as paramter,
# ... and '{}' will be replace by value of the 'name'
name = "lalung31231312"
with_name = greeting.format("PradeepChanged", "lalung")

print(with_name)
###############.input() function allows user to put value in a varible ####################
first_name = input("Enter your first name : ")  # input() always returns a 'string type'
last_name = input("Enter your last name : ")  # input() always returns a 'string type'
welcome = "Hello, {} {}, how are you?"
formated_name = welcome.format(first_name, last_name)
print(formated_name)