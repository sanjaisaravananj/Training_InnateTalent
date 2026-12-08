text = input()

upper = 0
lower = 0
digits = 0
special = 0

for ch in text:
    if ch.isupper():
        upper += 1
    elif ch.islower():
        lower += 1
    elif ch.isdigit():
        digits += 1
    else:
        special += 1

print(upper)
print(lower)
print(digits)
print(special)