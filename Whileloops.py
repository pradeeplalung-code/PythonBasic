# 'while loop' is used to repeat to run a same piece of code for UNDEFINED period of time based on users's input
# Whereas 'for loop' is used to repeat to run a same piece of code for DEFINED period of time based on users's input


# -- Ending a loop with user input --

user_input = input("Do you wish to run the program? (yes/no): ")

while user_input == "yes":
    print("We're running!")
    user_input = input("Do you wish to run the program again? (yes/no): ")

print("We stopped running.")