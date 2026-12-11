s = input()
ch = input()

result = ""

for char in s:
    if char != ch:
        result += char

print(result)