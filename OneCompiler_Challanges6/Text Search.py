import re

paragraph = input()
word = input()

matches = re.findall(r'\b' + re.escape(word) + r'\b', paragraph, re.IGNORECASE)

count = len(matches)

if count > 0:
    print("Found: Yes")
else:
    print("Found: No")

print("Occurrences:", count)