
### Recap of Python Data Structures ###
# Lists are used to store multiple items in a single variable.
# List items are ordered, changeable, and allow duplicate values.
# List items are indexed, the first item has index [0], the second item has index [1] etc.

mylist = ["apple", "banana", "cherry"]
print(mylist[0])  # Accessing first item in the list
print(f"I am mylist: {mylist[0]}")

# Tuples are similar to lists but are immutable (cannot be changed).
# Tuple items are ordered, unchangeable, and allow duplicate values.
# Tuple items are indexed, the first item has index [0], the second item has index [1] etc.

mytuple = ("apple", "banana", "cherry")
print(mytuple[1])  # Accessing second item in the tuple
print

# Sets are unordered collections of unique elements.
# Set items are unordered, unchangeable, and do not allow duplicate values.
# Set items are not indexed, so you cannot access items in a set by referring to an index.

myset = {"apple", "banana", "cherry"}
print(myset)
# Dictionaries store key-value pairs.
# Dictionary items are ordered (as of Python 3.7), changeable, and do not allow duplicate keys.
# Dictionary items are accessed via keys, not via index.

mydict = {"name": "John", "age": 30, "city": "New York"}
print(mydict["name"])  # Accessing value by key
print(f"I am mydict: {mydict['name']}")

print(type(mylist))
print(type(mytuple))
print(type(myset))
print(type(mydict))

j = "'John B'"
k = 24

print(f"I am {j}, and my age is {k} years old.")

first_name = input("Enter your first name : ")  # input() always returns a 'string type'
last_name = input("Enter your last name : ")  # input() always returns a 'string type'
welcome = "Hello, {} {}, how are you?"
formated_name = welcome.format(first_name, last_name)
print(formated_name)

class Car:
    def __init__(self, make, model, year):
        self.make = make
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Car Make: {self.make}, Model: {self.model}, Year: {self.year}")
my_car = Car("Toyota", "Corolla", 2020)
my_car.display_info()


class A:
    x = 6
    def display(self):
        print(f"Value of x is {self.x}")    
    def Add(self, a, b):
        return a + b
a = A()
a.display()
print(f"Accessing class variable x: {A.x}")
print(f"Adding 5 and 10 using Add method: {a.Add(5, 10)}")
## List operations ###

values= [10, 20, 30, 40, 50]
print(values[1:4])  # Slicing the list from index 1 to 3
print(values[:3])   # Slicing the list from start to index 2
print(values[2:])   # Slicing the list from index 2 to end
print(values[-3:])  # Slicing the last three elements of the list
values.insert(2, 25)  # Inserting 25 at index 2
print(values)
values.remove(40)     # Removing the value 40 from the list
print(values)
values.append(60)     # Appending 60 to the end of the list
print(values)   
del values[0]      # Deleting the first element of the list
print(values)   
print("Last value of the list:", values.pop())      # Popping the last element of the list
print(values)
values.sort()        # Sorting the list in ascending order
print("Sorted list:", values)
values.reverse()     # Reversing the list
print("Reversed list:", values)
print("Length of the list:", len(values))  # Getting the length of the list 
print("Maximum value in the list:", max(values))  # Getting the maximum value in the list
print("Minimum value in the list:", min(values))  # Getting the minimum value in the list
print("Sum of all values in the list:", sum(values))  # Getting the sum of all values in the list
# values.clear()       # Clearing all elements from the list
# print("Cleared list:", values)  
print("Index of value 30 in the list:", values.index(30))  # Getting the index of value 30 in the list
print("Count of value 20 in the list:", values.count(20))  # Counting
values.pop(0) # Removing the first element
print(values)
values.extend([70, 80, 90])  # Extending the list with another
print(values)
## tuple operations ###

thistuple = (10, 20, 30, 40, 50)
print(thistuple[1:4])  # Slicing the tuple from index 1 to 3
print(thistuple[:3])   # Slicing the tuple from start to index 2    
print(thistuple[2:])   # Slicing the tuple from index 2 to end
print(thistuple[-3:])  # Slicing the last three elements of the tuple    
print("Length of the tuple:", len(thistuple))  # Getting the length of the tuple
print("Maximum value in the tuple:", max(thistuple))  # Getting the maximum value in the tuple
print("Minimum value in the tuple:", min(thistuple))  # Getting the minimum value in the tuple
print("Sum of all values in the tuple:", sum(thistuple))  # Getting the     sum of all values in the tuple
print("Index of value 30 in the tuple:", thistuple.index(30))  # Getting the index of value 30 in the tuple
print("Count of value 20 in the tuple:", thistuple.count(20))  # Counting the occurrences of value 20 in the tuple  

### dictionary operations ###

thisdict = {
  "name": "John",   
  "age": 30,
  "city": "New York"
}

print(thisdict)
thisdict["car"] = "Toyota"  # Updating the value of the key "car"
print(thisdict)
thisdict["age"] = 31        # Updating the value of the key "age"  

print(thisdict)
print(thisdict.keys())      # Getting all keys in the dictionary

### IF-ELSE ###

a = 10
b = 20
if a > b:   
    print("a is greater than b")
else:
    print("b is greater than or equal to a")    
print("I am done IF-ELSE")

# Looping through a list    
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"I like {fruit}")
print("done Looping through a list")

###   while loop  ###
count = 0   
while count < 5:
    print("Count is:", count)
    count += 1  
print("done while loop")
###   while and if-else  ###
num = 1
while num <= 5:
    if num % 2 == 0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")
    num += 1    
print("done while and if-else")

#### while, if else and break  ###

i = 1
while i <= 10:
    if i == 6:
        print("Breaking the loop at i =", i)
        break
    print(i)
    i += 1      
print("done while, if else and break")
#### while, if else and continue  ###

j = 0
while j < 10:
    j += 1
    if j % 2 == 0:
        continue
    print(j)        
print("done while, if else and continue")

### while, if else, break and continue  ###

k = 1
while k < 10:       
    k += 1
    if k == 5:
        print("Breaking the loop at k =", k)
        break
    if k % 2 == 0:
        continue
        print("This will never be printed")
    print(k)
print("done while, if else, break and continue")    
### Functions definition is a block of reusable code that performs a specific task. ###
def greet(name):
    return f"Hello, {name}!"        
print(greet("Alice"))  # Calling the function with argument "Alice"
print(greet("Bob"))    # Calling the function with argument "Bob"
print("simple done Functions")

def add(a, b):
    return a + b

print(add(5, 10))  # Calling the function with arguments 5 and 10
print(add(20, 30)) # Calling the function with arguments 20 and 30  
print("done Functions with parameters")

def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)         
print(factorial(5))  # Output: 120
print(factorial(7))  # Output: 5040
print("done Recursive Functions")
### Lambda functions are small anonymous functions defined using the lambda keyword. ###
# They can take any number of arguments but can only have one expression.       

square = lambda x: x * x
print(square(5))  # Output: 25
print(square(10)) # Output: 100
print("done simple Lambda functions")   

add = lambda a, b: a + b
print(add(5, 10))  # Output: 15     
print(add(20, 30)) # Output: 50
print("done Lambda functions with multiple parameters")

factorial = lambda n: 1 if n == 0 or n == 1 else n * factorial(n - 1)
print(factorial(5))  # Output: 120
print(factorial(7))  # Output: 5040
print("done Recursive Lambda Functions")    
### classes and objects ###
class Dog:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def bark(self):
        return f"{self.name} says Woof!"
my_dog = Dog("Buddy", 3)
print(my_dog.bark())  # Output: Buddy says Woof!

""" Hell 
"""

# help(Dog)  # Displaying the documentation of the Dog class
