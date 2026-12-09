num = int(input())

count = [0] * 10

while num > 0:
    digit = num % 10
    count[digit] += 1
    num = num // 10

found = -1

for i in range(9, -1, -1):
    if count[i] > 1:
        found = i
        break

print(found)
