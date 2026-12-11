size=int(input())
li=list(map(int,input().split()))
for i in range(0,size):
  for j in range(0,size-i-1):
    if li[j]>li[j+1]:
      li[j],li[j+1]=li[j+1],li[j]
print(*li)