
n = int(input())
li = list(map(int, input().split()))

last = int(input())
li.append(last)

value, position = map(int, input().split())
li.insert(position, value)

rem = int(input())
li.remove(rem)

for i in li:
  print(i , end=" ")
