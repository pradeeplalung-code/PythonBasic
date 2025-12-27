cars =["ok","ok","ok", "faulty","ok","ok"]
print ( " ########## BREAK ##########")
for status in cars:
     if status == "faulty":
         print ("Stopping the production line !!!")
         break # Once you find the fault you won't proceed to next line and comes out of the loop
     print(f" This car is {status}")
    # print(f" This car is: {status}")

print ( " ########## CONTINUE  ##########")
for state in cars:
    if state  == "faulty":
        print(" Found the faulty car, skipping that car !!!")
        continue  # Once you find the fault you won't proceed to next line and comes out of the loop
    print(f" This car is {state}")
    print(f" Shipping to the customer")

