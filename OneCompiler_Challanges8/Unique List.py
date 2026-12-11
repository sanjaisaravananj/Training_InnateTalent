n = int(input())
if n == 0:
  print()
else:
  nums = list(map(int, input().split()))
  unique = []

  for x in nums:
    if x not in unique:
      unique.append(x)
  print(*unique)