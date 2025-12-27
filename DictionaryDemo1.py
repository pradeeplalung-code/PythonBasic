
###### Used of item() & values() for dictionaries #####
########### Code 1 ##############
friend_ages = {"Rolf" :56, "Pradeep":41, "Ayaan":7,"Ayaan":9}
for x in friend_ages:
    print(f"{x}|{friend_ages[x]}") # Or print(f"{x}|{friend_ages.get(x)}") # use of get() functions
############ Alernative of Code 1 using item() ##########
friend_ages = {"Rolf" :56, "Pradeep":41, "Ayaan":7,"Ayaan":9}
for x,y in friend_ages.items(): #
    print(f"Code 2 solution {x}:{y}")
############ use of values() #####
print("List of attendance values : ",friend_ages.values())