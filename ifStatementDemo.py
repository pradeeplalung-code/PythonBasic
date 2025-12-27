friend = "Rolf"
user_name = input("Enter your name: ")

if user_name == friend:
#if friend == user_name: # Work this way as well
    print("Hello, friend!")
else:
    print("Hello, stranger!")
print ("Print anyway")
#################

friends = ["Rolf", "Bob", "Anne"]
family = ["Jen", "Charlie"]

user_name = input("Enter your name: ")

if user_name in friends:
    print("Hello, friend!")
elif user_name in family:
    print("Hello, family!")
else:
    print("I don't know you.")