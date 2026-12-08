n = input()

freq = {}

for ch in n:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

result = -1

for ch in freq:
    if freq[ch] >= 2:
        if int(ch) > result:
            result = int(ch)

print(result)