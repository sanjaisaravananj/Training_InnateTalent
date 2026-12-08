time=int(input())
for i in range (1,time+1):
  string,step = input().split()
  step=int(step)
  print(string[::step])