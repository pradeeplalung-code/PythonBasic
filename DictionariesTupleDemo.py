# Dictionary inside a tuple
friends =(
    {"name":"Rolf Smith", "age":32},
    {"name":"Golf Kmith", "age":45},
    {"name":"Folf Lmith", "age":23}
)

print(friends[0]["name"])
print(friends[1]["name"])
print(friends[2]["name"])
print(friends[0]["age"])
print(friends[1]["age"])
print(friends[2]["age"])
############################

#We're first printing the 'numbers' property of element 0 in the list, which gives us the tuple. Then we're also printing out the first element of that tuple.
players = [
    {
        'name': 'Rolf',
        'numbers': (13, 22, 3, 6, 9)
    },
    {
        'name': 'John',
        'numbers': (22, 3, 5, 7, 9)
    }
]
print(players[0]['numbers'])
print(players[0]['numbers'][0])
print(players[1]['numbers'])
print(players[1]['numbers'][2])