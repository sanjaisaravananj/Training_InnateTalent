num=abs(int(input()))
oddsum=0
evensum=0
while num>0:
  digit=num%10
  if digit%2==0:
    evensum+=digit
  else:
    oddsum+=digit
  num=num//10
print(f"Sum of even digits={evensum}")
print(f"Sum of odd digits={oddsum}")