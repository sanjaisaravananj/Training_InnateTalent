num=int(input())
temp = num
count=len(str(num))
total=0
while num>0:
  digit=num%10
  total+=digit**count
  num=num//10

if total == temp:
  print("Armstrong Number")
else:
  print("Not Armstrong Number")