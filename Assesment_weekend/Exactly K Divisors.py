n, k = map(int, input().split())

num = n + 1

while True:
    count = 0
    i = 1

    while i <= num:
        if num % i == 0:
            count += 1
        i += 1

    if count == k:
        print(num)
        break

    num += 1
