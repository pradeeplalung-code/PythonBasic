class A():
    def foo(self, x):
       #print (f"executing foo(%s, %s)" % (self, x))
       self.x = x
       print (f'executing foo :{self.x}')
    def foo_1(self,x):
            #x = y
           #print(f"executing foo(%s)" % (x)
           # self.x = x
           print (f'executing foo :{x}')

    @classmethod
    def class_foo(cls, x):
        print ("executing class_foo(%s, %s)" % (cls, x))

    @staticmethod
    def static_foo(x):
        print ("executing static_foo(%s)" % x)
a=A()
a.foo(2)
#A.foo(1)
a.class_foo(1)
A.class_foo(1)
a.static_foo(2.3)
A.static_foo(3.2)

print('###########')
a.foo_1(3)