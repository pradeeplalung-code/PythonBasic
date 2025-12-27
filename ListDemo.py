# There are four collection data types in the Python programming language:
# 'List' []is a collection which is ordered and changeable. Allows duplicate members.
# 'Tuple'()is a collection which is ordered and unchangeable. Allows duplicate members.
# 'Set'() is a collection which is unordered and unindexed. No duplicate members.
# 'Dictionary' {}is a collection which is unordered, changeable and indexed. No duplicate members.
######## LIST #############
# Though you can keep nonhomogeneous elements in a list, but it is always encouraged and good practice to keep homogeneous values in List

fruits = ["Apple", "banana","Mango"]
print(fruits[0]) # Output : Apple
fruits.append ("Grape")
fruits.append ("Grape")
print(fruits) # Output : ['Apple', 'banana','Mango', 'Grape']
##### advanced Creating a list ####
# option 1
list_item = []  # empty list
list_item.append(0)
list_item.append(1)
list_item.append(2)
print(list_item)

# option2
list_item = []  # empty list
for e in range(3):
    list_item.append(e)

print(list_item)
# option3
list_item = [e for e in range(3)]
print(list_item)

