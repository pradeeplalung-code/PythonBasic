class Foo:
    @classmethod
    def hi(cls):
        print(cls.__name__)
`
    @staticmethod
    def hello(i):
        print (f"I don\'t take paramter {i}")

myobject = Foo()
myobject.hi()
#myobject.hello()
Foo.hi()
Foo.hello(5)
myobject.hello(7)