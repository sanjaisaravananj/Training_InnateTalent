L, R = map(int, input().split())

perfect = []

for num in range(L, R + 1):
    total = 0

    for i in range(1, num):
        if num % i == 0:
            total += i

    if total == num:
        perfect.append(num)

if perfect:
    print(*perfect)
else:
    print("No perfect numbers")