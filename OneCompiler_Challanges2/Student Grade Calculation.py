
mark1 = int(input())
mark2 = int(input())
mark3 = int(input())
mark4 = int(input())
mark5 = int(input())

Total_Marks = (mark1 + mark2 + mark3 + mark4 + mark5)
Average_Marks = Total_Marks / 5

print(f"Total Marks: {Total_Marks}")
print(f"Average Marks: {Average_Marks:.2f}")

if Average_Marks >= 90:
    print("Grade: A")
elif Average_Marks >= 80:
    print("Grade: B")
elif Average_Marks >= 70:
    print("Grade: C")
elif Average_Marks >= 60:
    print("Grade: D")
elif Average_Marks >= 50:
    print("Grade: E")
else:
    print("Grade: Fail")
