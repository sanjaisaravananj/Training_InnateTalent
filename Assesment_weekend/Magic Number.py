num = int(input())

while num > 9:
    total = 0

    while num > 0:
        digit = num % 10
        total += digit
        num = num // 10

    num = total

if num == 1:
    print("Magic Number")
else:
    print("Not a Magic Number")
