s=int(input())
a=list(map(int,input().split()))
k=int(input())
k=k%s
a.reverse()
a[0:k]=reversed(a[0:k])
a[k:] = reversed(a[k:])
print(a)