import sys

data = sys.stdin.read().split()

n = int(data[0])
m = int(data[1])

list1 = []
list2 = []

index = 2

for i in range(n):
    list1.append(int(data[index]))
    index += 1

for i in range(m):
    list2.append(int(data[index]))
    index += 1

result = []

for num in list1:
    result.append(num)

for num in list2:
    result.append(num)

print(*result)