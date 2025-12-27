class parent:
    def __init__(self, name):
        self.name = name
    def __meth1__(self):
        return f'My name is {self.name}'
    def __repr__(self):
        return f'My name is {self.name}'
class child(parent):
    def __init__(self,name,age):
        super().__init__(name)
        self.age =age
    def __meth2__(self):
        return f' and my age is  {self.age}'

    def __repr__(self):
        return f' and my age is  {self.age}'

child_object = child('Pradeep',46)
parent_object = parent('Pradeep')
print(child_object.__meth1__() + child_object.__meth2__())
print(f'{parent_object}{child_object}')

