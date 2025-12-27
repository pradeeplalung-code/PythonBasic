class FixedFloat:
    def __init__(self,amount):
        self.amount = amount

    def  __repr__(self):
        return f'<Fixed float {self.amount:.2f}>'
    def from_sum(self,value1,value2):
        return(value1+value2)

print(FixedFloat(213.945666))

print(FixedFloat(213.945666).from_sum(23,234))