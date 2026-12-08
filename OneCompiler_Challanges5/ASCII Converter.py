t = int(input())

for i in range(t):
    operation = input()

    if operation == "ENCODE":
        text = input()
        result = []

        for ch in text:
            result.append(str(ord(ch)))

        print(" ".join(result))

    elif operation == "DECODE":
        numbers = input().split()
        result = ""

        for num in numbers:
            result += chr(int(num))

        print(result)