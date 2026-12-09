n = int(input())

battery = 30

for i in range(n):
    command = input()

    if command == "C":
        battery += 10
    elif command == "U":
        battery -= 15
    elif command == "S":
        break

    if battery > 100:
        battery = 100

    if battery < 0:
        battery = 0

    if battery == 100:
        break

print("Final Battery:", battery, "%")
