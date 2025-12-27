grades_1 = [80,78,45,90] # List is the best & safest choice as you can append and keep duplicate
grades_1.append(78)
grades_1.append(72)
print(grades_1)
grades_2 = (80,78,45,90) #  Tuple the second best choice as you can concatenate and keep duplicate and provide less element to add
grades_2 = grades_2+(90,)
print(grades_2)

grades_3 = {80,78,45,90} #  Set the last and worse choice as you can append but  and can't keep duplicate.
grades_3.add(90) # this duplicate value will be not added though
print(grades_3 )


sum_1 = sum(grades_1)
length_1 = len(grades_1 )
average_1 = sum_1/length_1
print(average_1 )
sum_2 = sum(grades_2)
length_2 = len(grades_2 )
average_2= sum_2/length_2
print(average_2)
sum_3 = sum(grades_3)
length_3 = len(grades_3 )
average_3= sum_3/length_3
print(average_3 )