########
def divide(x,y):
    return x/y
##### Or Using Lambda #########
divide = lambda x,y:x/y
print(divide(6,2)) #Output = 3.0
##############

def average(sequence):
    return sum(sequence) / len(sequence)

students = [
    {"name": "Rolf", "grades": (67, 90, 95, 100)},
    {"name": "Bob", "grades": (56, 78, 80, 90)},
    {"name": "Jen", "grades": (98, 90, 95, 99)},
    {"name": "Anne", "grades": (100, 100, 95, 100)},
    {"name": "Anne", "grades": (50, 60)}
]
for student in students:
    print(average(student["grades"]))
###### Making it Lambda function ####
average = lambda sequence:sum(sequence) / len(sequence)
students = [
    {"name": "Rolf", "grades": (67, 90, 95, 100)},
    {"name": "Bob", "grades": (56, 78, 80, 90)},
    {"name": "Jen", "grades": (98, 90, 95, 99)},
    {"name": "Anne", "grades": (100, 100, 95, 100)},
    {"name": "Anne", "grades": (50, 60)}
]
for student in students:
    print(average(student["grades"]))
