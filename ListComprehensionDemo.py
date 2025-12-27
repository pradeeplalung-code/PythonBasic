numbers = [0,1,2,3,4]
doubled_numbers = []

for number in numbers:
    doubled_numbers.append(number*2)
print(doubled_numbers)

####### List comprehension #######

numbers = [0,1,2,3,4]
doubled_numbers = [_ * 2 for _ in range(5)]
print(doubled_numbers)

########################
friend_ages = [22,45,32,39, 43]
age_string =[f"My friend is {age} years old." for age in friend_ages ]
print(age_string)

#######################
friend = input("Enter your friend's name: ")
friends = ["Rolf","Golf","Colf","Kolf","Solf"]

friends_lower =[name.lower()  for name in friends]
print(friends_lower)
if friend.lower() in friends_lower:
    friend_titlecased = friend.title()
    print(f"{friend.lower()} is one of your friend")
    print(f"{friend_titlecased} is one of your friend")

