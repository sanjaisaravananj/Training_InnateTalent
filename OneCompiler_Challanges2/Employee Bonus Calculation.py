sal = float(input())
exp = int(input())
if exp>10:
    b= sal * 0.20
elif exp>=6:
    b=sal*0.15
elif exp>=3:
    b=sal*0.10
else:
    b=sal*0.05

finalsal=sal+b
print("Bonus: Rs.", b)
print("Final Salary: Rs.", finalsal)