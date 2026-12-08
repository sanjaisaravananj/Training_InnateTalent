num = int(input())
n = abs(num)
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

if num < 0:
    reverse = -reverse

print(reverse)