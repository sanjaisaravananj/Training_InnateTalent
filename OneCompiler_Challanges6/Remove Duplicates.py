string = input()
res = ""
for i in string:
  if i not in res:
    res+=i
print (res)