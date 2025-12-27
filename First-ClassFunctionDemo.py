
# First-class function : All functions in Python are just variables, which means you can pass them to other functions as arguments.
# A function you can pass to another function as an argument. All functions in Python(both named and lambda) are first-class functions
avg = lambda seq: sum(seq)/len(seq)
total = lambda seq: sum(seq)
top = lambda seq: max(seq)

operations = {
    "average" : avg,
    "total" : total,
    "top" : top

}

students = [
    {"name": "Rolf", "grades": (67, 90, 95, 100)},
    {"name": "Bob", "grades": (56, 78, 80, 90)},
    {"name": "Jen", "grades": (98, 90, 95, 99)},
    {"name": "Anne", "grades": (100, 100, 95, 100)},
    {"name": "Anne", "grades": (50, 60)}
]
for student in students:

    name_student = student["name"]
    grades_student = student["grades"]

    print(f"Student :{name_student}")
    print(f"Grades :{grades_student}")

    # operation = input("Enter 'Average','total', or 'top': ")
    operation = input("Enter 'average','total',or 'top' : ")
    operation_function = operations[operation]
    print(operation_function(grades_student))

    # if operation == "average":
    #     print(avg(grades_student))
    # elif operation == "total":
    #     print(total(grades_student))
    # elif operation == "top":
    #     print(top(grades_student))

