list_2D = []

for i in range(3):
    list_2D.append(list(map(int, input().split())))

for i in range(3):
    for j in range(i+1, 3):
        list_2D[i][j], list_2D[j][i] = list_2D[j][i], list_2D[i][j]

for i in list_2D:
    print(*i)