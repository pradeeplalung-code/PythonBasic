# You can evaluate any expression in Python, and get one of two answers, True or False.
age = 20
is_over_age = age >= 18
is_under_age = age < 18
is_twenty = age ==20 # '== 'Check whether age is exactly same as 20 whereas '=' assigning a value to a variable
print (is_over_age)
#################
my_number  = 5
user_number = int(input("Enter your number :"))
matches = my_number == user_number
print(f"You go it right: {matches}")
#################
age = int(input("Enter your age : "))
usually_working =age >=18 and age<=65
print(f"At {age}, you are usually working : {usually_working}")
#################
# 'and' gives you first value if it False, otherwise it gives you the second value
# 'or' gives you first value if it True, otherwise it gives you the first value
name = 0 and 9
print (name) # Output: 0

name = 9 and 0
print (name) # Output 0

name = 0 or 9
print (name) # Output: 9

name = 9 or 0
print (name) # Output 9
########

print(not True) # Output : False
print(not False) # Output : True


