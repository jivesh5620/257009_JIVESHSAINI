# calculator
    
num1 = int(input("Enter a Number1 :"))
num2 = int(input("Enter a Number2 :"))
opera = input("Enter a Operation")

if opera == '+':
  print("Sum of these number :",num1+num2)

elif opera == '-':
  print("Subtraction of these number :",num1-num2)

elif opera == '*':
  print("Multiplication of these number :",num1*num2)


elif opera == '/':
  print("Dividation of these number :",num1/num2)


else :
  print("Invalid Operation")
