
n = int(input())
set1 = set(map(int, input().split()))

m = int(input())
set2 = set(map(int, input().split()))

result = sorted(set1.symmetric_difference(set2))

print("{" + ", ".join(map(str, result)) + "}")
