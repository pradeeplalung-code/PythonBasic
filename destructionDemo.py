########## Destructuring and un-packing variables ################
### https://blog.tecladocode.com/destructuring-in-python/ ####
currencies = (1.8, 1.2)

usd,eur = currencies
print (f"{usd} and {eur}")

friends = [("Rolf",27),("Golf",87),("Dolf",72),("Colf",22),("Kolf",52)]

for friend in friends:
    name = friend[0] # index of Rolf, Golf and Dolf is always 0
    age = friend[1]  # index of 27, 87 and 72 is always 1
                     # and it will run for 3 times as 3 tuple inside the list
    print(f"{name} is {age} year old.")


print("#### Another way you can do below call destructuring1 ####")
for friend  in friends:
     name, age = friend
     name = friend[0]
     age = friend[1]
     print(f"{name} is {age} year old1.")
print("#### Another way you can do below call destructuring2 ... This is BEST and short approach ####")
for name, age in friends:
         print(f"{name} is {age} year old1.")