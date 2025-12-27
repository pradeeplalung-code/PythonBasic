cars =["ok","ok","ok","ok","ok","ok"]
all_success = True
for status in cars:
  if status == "faulty":
    print("Stopping the production")
    all_success = False
    break
  print(f"This car is {status}")
  print("Shipping new car to customer")
if all_success:
   print("All cars built successfully. No faulty cars")
print("################### ELSE use ######################")


cars =["ok","ok","ok","ok","ok","ok"]
for status in cars:
  if status == "faulty":
    print("Stopping the production")
    break
  print(f"This car is {status}")
  print("Shipping new car to customer")
else:
print("All cars built successfully. No faulty cars")