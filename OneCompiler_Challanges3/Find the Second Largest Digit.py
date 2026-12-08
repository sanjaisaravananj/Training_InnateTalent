num=abs(int(input()))
maxx=minn=-1
if num==0:
  print("-1")
else:
  while num>0:
    digit=num%10
    if digit > maxx:
      minn=maxx
      maxx=digit
    elif digit<maxx and digit>minn:
      minn=digit
    num=num//10
  print(minn)
    
    