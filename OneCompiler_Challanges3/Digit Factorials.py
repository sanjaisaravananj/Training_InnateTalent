num=int(input())
if num == 0:
  print(1)
else:
  summ=0
  while num>0:
    digit = num % 10
    fact=1
    for i in range (1,digit+1):
      fact=fact*i
    summ= summ+fact
    num = num//10
  print(summ)