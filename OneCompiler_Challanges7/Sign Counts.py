size = int(input())
li = list(map(int,input().split()))
positive = 0 
negative = 0
zero = 0 
for i in li:
  if i<0:
    negative+=1
  elif i>0:
    positive+=1
  else:
    zero+=1
print(positive,negative,zero)