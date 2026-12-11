grid = []
while len(grid) < 3:
  line = input().strip()
  if line:
    grid.append([int(x) for x in line.split()])

for row in grid:
  n = len(row)
  for i in range(n):
    for j in range(0, n - i - 1):
      if row[j] > row[j + 1]:
        row[j], row[j + 1] = row[j + 1], row[j]

for row in grid:
  print(*row)