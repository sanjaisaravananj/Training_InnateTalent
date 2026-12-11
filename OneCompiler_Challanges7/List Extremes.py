
n = int(input())
arr = list(map(int, input().split()))

largest = arr[0]
smallest = arr[0]

for num in arr:
    if num > largest:
        largest = num

    if num < smallest:
        smallest = num

print(largest, smallest)
