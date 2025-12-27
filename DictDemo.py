# 'dict()' function turn data into dictionary
# Tuple inside a list
friends = [("Rolf", 32),("Dolf", 39),("Golf", 91)]
friends_ages = dict(friends)
print (friends_ages)

def arg(x,y):
    return x*y

type = {
    "Cricket" : arg,
    "English" : "language",
    "Apple": "fruit"

}

type_function = type["Cricket"] #  'age(x,y)' is assigned to 'type_function'
print(type_function(5,6))

