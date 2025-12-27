friends = ["Rolf","Golf","Colf","Kolf","Solf","jose"]
counter = 1
for friend in friends:

    print(f'{counter}.{friend}')
    counter = counter+1

##### Alterative enumerate()######
# The enumerate() method adds counter to an iterable and returns it (the enumerate object)

friends = ["Rolf","Golf","Colf","Kolf","Solf","jose"]
for counter, friend in enumerate(friends,start=1): # by default counter always start with 0, so make it 1
    print(f'{counter}.{friend}')

    print(list(enumerate(friends)))
    print(dict(enumerate(friends)))
    print(set(enumerate(friends)))
    print(tuple(enumerate(friends)))

    friends = ["Rolf", "Golf", "Colf", "Kolf", "Solf", "jose"]
    print( [name.upper() for name in friends])

    guests = [('rolf', 25), ('adam', 28), ('jen', 24)]
    print(dict(guests))