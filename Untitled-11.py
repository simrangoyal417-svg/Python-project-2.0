student_height = input("Input the list of height of every student: ")
input_height = student_height.split(",")
for i in range(0, len(input_height)):
    input_height[i] = int(input_height[i].strip())
print("Heights:", input_height)

average_height = sum(input_height)/len(input_height)
total_height=round(average_height)
print("Average height:",total_height )

