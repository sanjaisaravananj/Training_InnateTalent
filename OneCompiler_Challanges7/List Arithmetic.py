numbers = list(map(int,input().split()))
total = 0 
mul = 1
for ch in numbers:
  total += ch
  mul *= ch
print(total)
print(mul)