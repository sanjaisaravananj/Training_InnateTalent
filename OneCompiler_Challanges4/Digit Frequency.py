n = input()

freq = {}

for ch in n:
    if ch in freq:
        freq[ch] += 1
    else:
        freq[ch] = 1

max_count = max(freq.values())

result = []

for ch in freq:
    if freq[ch] == max_count:
        result.append(ch)

print(min(result))