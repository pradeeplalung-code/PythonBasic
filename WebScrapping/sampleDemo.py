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