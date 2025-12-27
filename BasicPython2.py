############# Advanced SET operation ##############

friends = {"James","Lawson", "Amy","Kapil"}

aboard_friends = {"James","Amy","Truman"}

local_friends = friends.difference(aboard_friends)

print(local_friends)
local_friends = aboard_friends.difference(friends)
print(local_friends)

all_friends = friends.union(aboard_friends)
print(all_friends)

common_friends = friends.intersection(aboard_friends)
print(common_friends)

common_friends1 = aboard_friends.intersection(friends)
print(common_friends1)
########### Python Data Types ##########################
 # 1. Python Numeric Data Type
 # 2. Python String Data Type
 # 3. Python List Data Type
 # 4. Python Tuple
 # 5. Python Dictionary
#####################################



