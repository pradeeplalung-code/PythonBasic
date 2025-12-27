students =[
    {"name":"Rolf", "grade":90},
    {"name":"Dolf", "grade":80},
    {"name":"Colf", "grade":70}
]

for student in students: # one new element (student) in list(students)
    first_name = student["name"]
    grade_num = student["grade"]
    print(f'His/her name: {first_name} and grade is :{grade_num}')

###################

for index in range(2,10,3): #start from 2 till 10 but 2, 2+3, 2+3+3
    print(index)


#################
my_friends = {
    'Jose': 6,
    'Rolf': 12,
    'Anne': 6
}

do_i_know = 'Jose'

if do_i_know in my_friends:
    print(f'I know {do_i_know}')