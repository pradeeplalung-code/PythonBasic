#A dictionary is a collection which is ordered (Python3.7), changeable and indexed.
# ... In Python dictionaries are written with curly brackets, and they have keys and values and all keys must be unique, if tries to then
# ... last found value will replace previous value
friend_ages = {"Rolf" :56, "Pradeep":41, "Ayaan":7,"Ayaan":9}
print(friend_ages["Rolf"]) # One way to get value from key
print(friend_ages.get("Pradeep")) # Another way using get() function

friend_ages["Cob"] = 45 # To add a key value pair in dictionaries
friend_ages["Rolf"] = 65
print(friend_ages)
print(f"number of elements : {len(friend_ages)}")

############
my_friends = {
    'Jose': {'last_seen': 6},
    'Rolf': {'surname': 'Smith'},
    'Anne': 6
}
print(my_friends['Jose'])

###############
my_friends = {
    'Jose': {'last_seen': 6},
    'Rolf': {'surname': 'Smith'},
    'Anne': 6
}
# my_friends['Jose'] gives us a dictionary, and we're then accessing the 'last_seen' property of that dictionary, which gives us the value 6.
print(my_friends['Jose']['last_seen'])

##########
############
my_friends = {
    'Jose': {'last_seen': {6,7,8}},
    'Rolf': {'surname': 'Smith'},
    'Anne': 6
}
print(my_friends['Jose']['last_seen'])