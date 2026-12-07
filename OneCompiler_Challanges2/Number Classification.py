n = int(input())
if n > 0:
  print("Positive")
  if n % 2 == 0:
    print("Even")
  else:
    print("Odd")
elif n < 0:
  print("Negative")
  if n % 2 == 0:
    print("Even")
  else:
    print("Odd")
else:
  print("Zero")
  print("Even")