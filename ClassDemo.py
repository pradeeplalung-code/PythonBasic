class A:
    x = 23

    @staticmethod
    def add(i):
        y = i*3
        return y
p1 = A()
z = p1.add(9)
print(p1.x)
print(z)

