name = input()

result = ""
new_word = True

for ch in name:
    if ch == ' ':
        new_word = True
    else:
        if new_word:
            if result != "":
                result += "."
            result += ch.upper()
            new_word = False

print(result)