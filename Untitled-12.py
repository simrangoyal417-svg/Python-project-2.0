list_of_marks =input("Input the list of marks of your class")
students_score=list_of_marks.split(",")
for n in range(0,  len(students_score)):
    students_score[n]=int(students_score[n].strip())
print(students_score)
highest_marks=0

for h in   students_score:
    if h < highest_marks:
        highest_marks = h
print(f"YOur highest score is:{highest_marks}")