
row_size, col_size = map(int, input().split())

t_D = []

for r in range(row_size):
    o_D = list(map(int, input().split()))
    t_D.append(o_D)

for r in t_D:
    print(*r)
