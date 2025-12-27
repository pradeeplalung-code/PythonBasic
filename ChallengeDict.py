# Dictionary inside List
# For each of the two players, print out a string like this: "Player PLAYER_NAME got 3 numbers right.".
# Of course, replace PLAYER_NAME by their name, and the 3 by the amount of numbers they matched with lottery_numbers.
# You'll have to access each player's name and numbers, and calculate the intersection of their numbers with lottery_numbers.
# Then construct a string and print it out.
lottery_numbers = {13, 21, 22, 5, 8}
player_number =[
    {
    'name': 'Pradeep',
    'numbers': {1, 2, 3, 8, 5}
    },
    {'name': 'Ayaan',
    'numbers': {1, 2, 3, 4, 5}
     }

]

player_name = player_number[0]['name']
print(player_name)
player_num = player_number[0]['numbers'].intersection(lottery_numbers)
print(player_num)
print(f'Player {player_name} got {len(player_num)} numbers right')



#player_num = {player_number[0]['numbers']}
#print (player_num.intersection(lottery_numbers))
#number = {Player_number[1]["numbers"]}
#lottery_num_match = lottery_numbers.intersection(number)