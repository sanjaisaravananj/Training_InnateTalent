size1 = int(input())
set1 = set(map(int, input().split()))

size2 = int(input())
set2 = set(map(int, input().split()))

union_set = set1.union(set2)
Intersection_set = set1.intersection(set2)
Difference_set = set1.difference(set2)
Symmetric_difference_set = set1.symmetric_difference(set2)

print(f"Union:", *union_set)
print(f"Intersection:", *Intersection_set)
print(f"Difference (A - B):", *Difference_set)
print(f"Symmetric difference:", *Symmetric_difference_set)