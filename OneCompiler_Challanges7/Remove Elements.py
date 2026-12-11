n = int(input())
arr = list(map(int, input().split()))
target = int(input())

result = []

for num in arr:
    if num != target:
        result.append(num)

print(*result)