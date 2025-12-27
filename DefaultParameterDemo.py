def add(x,y=3):
    total = x+y
    return total

print(add(5)) # Output = 8, default y = 3 and [add(x=2,5) won't work] but [add(2,y=5) will work]

print(1,2,3,4, sep = "-")