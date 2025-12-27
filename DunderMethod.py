class Student:
    def __init__(self,name):
        self.name = name

movies = ['Matrix','Finding Nemo']


sports = ('Cricket','Tennis','Football')

players = {'David','Roger','Kapil'}

personSport = {"David":"Foobal","Roger":"Tennis","Kapil":"Cricket"}

print(movies.__class__)
print(sports.__class__)
print(players.__class__)
print(personSport.__class__)

class Garage:
    def __init__(self):
        self.cars = []
    def __length__(self):# Cutomized method
        return len(self.cars)
    def __len__(self): # in-built dundun method
        return len(self.cars)
    def __index__(self,i): # Cutomized method
        return self.cars[i]
    def __getitem__(self, i):# in-built dundun method
        return self.cars[i]
ford = Garage()
ford.cars.append("Fiesta")
ford.cars.append("Focus")
print(f'Customised method output : {ford.__length__()}')
print(len(ford))
print(f'Customised method output : {ford.__index__(0)}')
print(f'Customised method output : {ford.__index__(1)}')
print(ford[0])
print(ford[1])
