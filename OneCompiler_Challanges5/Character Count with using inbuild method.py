text = input()
ch = input()

counter = 0

for i in text:
    if i == ch:
        counter += 1

print(counter)