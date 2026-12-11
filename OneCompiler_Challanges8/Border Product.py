
row_size,col_size=map(int,input().split())
two_D_list=[]
for row in range(0,row_size):
  one_D_list=list(map(int,input().split()))
  two_D_list.append(one_D_list)
product=1 
for i in range(0,row_size):
  for j in range(0,col_size):
    if i==0 or i==row_size-1 or j==0 or j==col_size-1 :
      product=product*two_D_list[i][j]

print(product)

list_2D=[]
for row in range(0,3):
  one_D_list=list(map(int,input().split()))
  list_2D.append(one_D_list)
