
n = int(input())
attended = set(map(int, input().split()))

all_rolls = set(range(1, n + 1))

missing = sorted(all_rolls.difference(attended))

print("{" + ", ".join(map(str, missing)) + "}")
