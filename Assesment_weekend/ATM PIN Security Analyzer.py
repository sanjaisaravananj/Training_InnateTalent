pin = input()

if len(pin) == 4 and pin.isdigit():
    a = int(pin[0])
    b = int(pin[1])
    c = int(pin[2])
    d = int(pin[3])

    if a == b == c == d:
        print("Weak PIN")

    elif a + b == c + d:
        print("Weak PIN")

    elif (a % 2 == 0 or b % 2 == 0 or c % 2 == 0 or d % 2 == 0) and (a % 2 != 0 or b % 2 != 0 or c % 2 != 0 or d % 2 != 0):
        print("Secure PIN")

    else:
        print("Weak PIN")
else:
    print("Weak PIN")
