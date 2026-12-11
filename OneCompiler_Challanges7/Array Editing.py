n = int(input())
arr = list(map(int, input().split()))

operation = input().split()

if operation[0] == 'D':
    index = int(operation[1])
    arr.pop(index)

elif operation[0] == 'U':
    index = int(operation[1])
    value = int(operation[2])
    arr[index] = value

if len(arr) == 0:
    print("EMPTY")
else:
    print(*arr)