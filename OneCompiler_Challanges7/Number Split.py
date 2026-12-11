
n = int(input())
arr = list(map(int, input().split()))

positive = []
negative = []

for num in arr:
    if num > 0:
        positive.append(num)
    elif num < 0:
        negative.append(num)

print(*positive)
print(*negative)
