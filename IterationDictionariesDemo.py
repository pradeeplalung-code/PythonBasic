friends_ages = {"Rolf": 27,"Golf":87,"Dolf":72,"Colf":22,"Kolf":52}


for name in friends_ages: # Output - only key
    print(f"Only name : {name} ")
for age in friends_ages.values(): # Output - only value
        print(f"Only age : {age} ")
for name, age in friends_ages.items(): # Outpur - Key-Value pair
    print(f"{name} is {age} years old")