size=int(input())
if size!=0:
  li=list(map(int,input().split()))
  setval=set(li)
  sort_list=sorted(setval)
  print("{",end="")
  print(*sort_list,sep=", ",end="")
  print("}",end="")
else :
   print("{}")