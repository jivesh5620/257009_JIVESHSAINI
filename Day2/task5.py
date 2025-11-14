student_marks = {"Mohit":95,"Jivesh":96,"Vansh":99, "Dipankar":100 , "Rahul":15}
for student,mark in student_marks.items():
 if mark >= 95  :
    grade = 'A+'
 elif mark>=80:
    grade = 'A'
 elif mark>=65:
    grade = 'B+'
 elif mark>=35 :
    grade = 'B'
 else:
    grade = 'C'
 print(f"{student} Scored {mark} and {grade}")