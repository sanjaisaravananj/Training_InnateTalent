
n = int(input())
if n == 0:
    print("Empty Tank")
elif n <= 25:
    print("Low Water")
elif n <= 75:
    print("Medium Water")
elif n <= 99:
    print("High Water")
else:
    print("Tank Full")