name = input().strip()
roll_number = input().strip()
department = input().strip()
mark = int(input().strip())

student = (name, roll_number, department, mark)

print(f"Student Name: {student[0]}")
print(f"Roll Number: {student[1]}")
print(f"Department: {student[2]}")
print(f"Mark: {student[3]}")