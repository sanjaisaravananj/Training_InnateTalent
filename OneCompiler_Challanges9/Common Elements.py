
n = int(input())
set1 = set(map(int, input().split()))

m = int(input())
set2 = set(map(int, input().split()))

common = sorted(set1.intersection(set2))

print("{" + ", ".join(map(str, common)) + "}")
