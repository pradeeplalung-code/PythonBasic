# @property decorator is a built-in decorator in Python for the property() function.
# It converts a method as property (Treat method like a variable provided method is not carry parameter other than self)
class Parent:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    @property
    def take_name(self):
        return f'My name is {self.name}'
    @property
    def take_age(self):
        return f'My age is {self.age}'

class Child(Parent):
    def __init__(self, name, age,salary):
        super().__init__(name,age)
        self.salary = salary

    @property
    def weekly_salary(self):
        return f'My weekly salary is {self.salary*37.5}'


child_object = Child('Pradeep',45, 15.99)
print(child_object.take_name)
print(child_object.take_age)
print(child_object.weekly_salary)