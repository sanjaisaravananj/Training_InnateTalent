s=int(input())
a=tuple(map(int,input().split()))
start=0 
end=s-1
ind=True
while start<end:
  if a[start]!=a[end]:
    ind=False
    break
  start+=1
  end-=1
if ind:
  print("YES")
else :
  print("NO")