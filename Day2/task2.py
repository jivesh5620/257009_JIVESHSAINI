#grade system according to marks

marks = int(input("Enter your marks to check your Grade :"))
if marks > 95  :
    print("Grade A++")
elif marks >80:
    print("Grade A")
elif marks>=65:
    print("Grade B")
elif marks>=35 :
    print("Grade C")
else :
    print("Student are Failed")