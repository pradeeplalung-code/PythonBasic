# 'Tuple' is a collection which is ordered and unchangeable. Allows duplicate members.
# Tuple is identified by '()' but a=b(10) is not tuple Python will assume this as mathematical operation
#... so instread you can put a = b(10,) or a = 10,
friends = ("Pradeep", "Ravi", "Bijit")
friends = friends+("Jayanta",)
print(friends)

############
num = (9,8,7,5)
num = num + ("9",)

print(num)