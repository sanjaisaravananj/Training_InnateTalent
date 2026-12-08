num = int(input())
if num<=1:
  print("Not Prime Number")
else:
  for i in range (2,num//2):
    if num % i ==0:
      print("Not Prime Number")
      break
  else:
    print("Prime Number")
