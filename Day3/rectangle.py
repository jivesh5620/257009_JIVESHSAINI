#find the area of rectangle using class

class rectangle :

    def __init__(self,length,breath):
    
     self.length = length
     self.breath = breath

    def area(self):
        return self.length * self.breath

result = rectangle(int(input("Enter length: ")),int(input("Enter breath: ")))
print("Area of rectangle is:",result.area())

result.area()
