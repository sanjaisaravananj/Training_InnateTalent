s = input()

count = 0

for ch in s:
    count += 1

result = ""
i = count - 1

while i >= 0:
    result = result + s[i]
    i -= 1

print(result)