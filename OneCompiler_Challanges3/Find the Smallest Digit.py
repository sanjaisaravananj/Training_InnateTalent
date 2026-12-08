num=abs(int(input()))

if num==0:
  print(0)
else:
  min1_val=10
  while num>0:
    digit=num%10
    if digit < min1_val:
      min1_val=digit
    num = num//10
print(min1_val)