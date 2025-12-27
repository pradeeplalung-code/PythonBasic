friends = ["jose","Bolf","Rolf","Kolf","Solf", "mike"]
time_since_seen = [3,7,4,7,11,4,8,9]

long_timers = {

    friends[i] : time_since_seen[i]
    for i in range(len(friends))
    if time_since_seen[i] >5
}

print (long_timers)

#### Alternative via zip()####
friends = ["jose","Bolf","Rolf","Kolf","Solf", "mike"]
time_since_seen = [3,7,4,7,11,4,8,9]

long_timers_list = list(zip(friends,time_since_seen))
long_timers_dict = dict(zip(friends,time_since_seen))
print(long_timers_list)
print(long_timers_dict)