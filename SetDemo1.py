arts_friends = {"a","b","c"}
science_friends = {"c","x"}

arts_but_not_science = arts_friends.difference(science_friends) # keeping the arts_friends removing the science

print(arts_but_not_science)

not_in_both = arts_friends.symmetric_difference(science_friends)
print(not_in_both)

both_arts_science = arts_friends.intersection(science_friends)
print(both_arts_science)



