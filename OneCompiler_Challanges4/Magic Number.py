n = input()

while len(n) > 1:
    total = 0

    for ch in n:
        total += int(ch)

    n = str(total)

if n == "1":
    print("Magic Number")
else:
    print("Not a Magic Number")