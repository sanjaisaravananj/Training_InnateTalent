num = input()

if len(num) == 6 and num.isdigit():
    total = 0
    even = 0

    for i in num:
        digit = int(i)
        total += digit

        if digit % 2 == 0:
            even += 1

    if total % 3 == 0 and num[0] != num[5] and even >= 2:
        print("Valid Transaction ID")
    else:
        print("Invalid Transaction ID")
else:
    print("Invalid Transaction ID")
