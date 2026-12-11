number = input()

if len(number) > 4:
    masked = '*' * (len(number) - 4) + number[-4:]
else:
    masked = number

print(masked)