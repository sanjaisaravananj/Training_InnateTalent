L, R = map(int, input().split())

import math

strong = []

for num in range(1, 1000000001):
    temp = num
    total = 0

    while temp > 0:
        digit = temp % 10
        total += math.factorial(digit)
        temp //= 10

    if total == num:
        strong.append(num)

    if num > R:
        break

result = []

for num in strong:
    if L <= num <= R:
        result.append(num)

if result:
    print(*result)
else:
    print(-1)