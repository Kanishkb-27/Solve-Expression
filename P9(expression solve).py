class expression:
    def __init__(self,num1,num2,num3):
        self.num1=num1
        self.num2=num2
        self.num3=num3
    def add(self):
        return self.num1+self.num2+self.num3
print("Enter three numbers")
x=int(input("Number 1:"))
y=int(input("Number 2:"))
z=int(input("Number 3:"))
obj=expression(x,y,z)
print(obj.add())