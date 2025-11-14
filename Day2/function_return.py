# function with a return statement
def square(number):
    return number * number
print(square(6))

def operator(num1 ,num2):
    return num1+num2, num1-num2, num1*num2, num1/num2

print(operator(int(input("Enter first number: ")), int(input("Enter second number: "))))