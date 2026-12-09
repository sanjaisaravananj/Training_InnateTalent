floors = int(input())
floor = int(input())
passengers = int(input())

weights = list(map(int, input().split()))

total = sum(weights)

print("Total Weight:", total, "kg")

if total > 500:
    print("Lift Status: Overloaded")
    print("Lift Movement: Not Allowed")

else:
    print("Lift Status: Approved")

    n = int(input())
    commands = input().split()

    for i in range(n):
        if commands[i] == "U":
            if floor < floors - 1:
                floor += 1
            else:
                print("Invalid Movement: Maximum Floor Reached")

        elif commands[i] == "D":
            if floor > 0:
                floor -= 1
            else:
                print("Invalid Movement: Ground Floor Reached")

    print("Final Floor:", floor)
