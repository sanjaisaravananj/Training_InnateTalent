size=int(input())
if size!=0 :
  li=list(map(int,input().split()))
  dic={}
  for i in li :
    if i not in dic :
      dic[i]=1 
    else :
      dic[i]=dic[i]+1
      
  li=sorted(dic)
  for i in li :
    print(i,dic[i])
else :
  print("")