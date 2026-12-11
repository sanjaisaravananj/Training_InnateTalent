str1 = input()
str2 = input()

if len(str1) != len(str2):
    print("NO")
else:
    count = [0] * 26

    for ch in str1:
        count[ord(ch) - ord('a')] += 1

    for ch in str2:
        count[ord(ch) - ord('a')] -= 1

    if all(x == 0 for x in count):
        print("YES")
    else:
        print("NO")