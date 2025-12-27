ages = [22,35,27,21,20]
odds = [ age for age in ages if age%2==1] # You need to be carefull as it becomes long and complicated
print(odds)

#############
#friend = input("Enter your friend's name: ")
friends = ["Rolf","Golf","Colf","Kolf","Solf","josE"]

guests = ["jose","Bolf","Rolf","Kolf","Solf", "mike"]


#friends_lower = set([f.lower() for f in friends])
#Or you create a set using {} friends_lower = {f.lower() for f in friends}
guests_lower =set([ g.lower() for g in guests])

coming_to_party = friends_lower.intersection(guests_lower)
print(coming_to_party)

friends_lower = tuple([f.lower() for f in friends])
guests_lower =tuple([ g.lower() for g in guests])
print (f"Hello : {friends_lower}")
################# List comprehension #########

friends = ["Rolf","Golf","Colf","Kolf","Solf","josE"]

guests = ["jose","Bolf","Rolf","Kolf","Solf", "mike"]

friends_lower = [f.lower() for f in friends]
guests_lower = [ g.lower() for g in guests]

friends_guests =[ name.title() for name in guests if name.lower() in friends_lower] #in guests_lower if for name in friends_lower ]
print(friends_guests)