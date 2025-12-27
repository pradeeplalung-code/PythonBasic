class FixedFloat:
    def __init__(self,amount):
        self.amount = amount

    def  __repr__(self):
        return f'<Fixed float {self.amount:.2f}>'

    # def from_sum(self,value1,value2):
    #     #self.value1 = value1
    #     #self.value2 = value2
    #     return(value1+value2)
    @staticmethod
    def from_multiplication(self, value1,value2):
        self.value1 = value1
        self.value2 = value2
        return value1*value2
#number = FixedFloat(212.8911999)

#print(number)
print(FixedFloat.from_multiplication(12,12))

#print(FixedFloat(213.945666).from_sum(23,234))