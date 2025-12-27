numbers = [1,2,3]
double = [x*2 for x in numbers] # create a new list
print(double)

########Code1##############
friends = ["Rolf","Sam","Samantha","Saurabh","Jen"]
starts_s_friends = [] # create a new list

for x in friends:
    if x.startswith("S"):
        starts_s_friends.append(x)
print("Code 1 :",starts_s_friends)
########alternative of Code1##############
friends = ["Rolf","Sam","Samantha","Saurabh","Jen"]
starts_s_friends = [x for x in friends if x.startswith("S")] # create a new list
print("Code 2 :", starts_s_friends)
#######################


