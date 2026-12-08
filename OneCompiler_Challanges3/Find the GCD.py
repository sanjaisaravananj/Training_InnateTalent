num1,num2= map(int,(input().split()))
gcd = 0
for i in range (1,min(num1,num2)+1):
  if num1%i==0 and num2%i==0:
    gcd=i
print(gcd)