
n = int(input())
li = list(map(int, input().split()))

even = []
odd = []

for num in li:
    if num % 2 == 0:
        even.append(num)
    else:
        odd.append(num)

if even:
    print("Even:", *even)
else:
    print("Even: NONE")

if odd:
    print("Odd:", *odd)
else:
    print("Odd: NONE")
