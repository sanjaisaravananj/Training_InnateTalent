n = int(input())
if n > 0:
  nums = list(map(int, input().split()))
  counted = []
  for x in nums:
    if x not in counted:
      counted.append(x)
      print(f"{x} - {nums.count(x)} times")