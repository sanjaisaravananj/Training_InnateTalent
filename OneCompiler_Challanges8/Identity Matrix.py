n = 0
while True:
  line = input().strip()
  if line:
    n = int(line)
    break

matrix = []
while len(matrix) < n:
  line = input().strip()
  if line:
    nums = [int(x) for x in line.split()]
    matrix.append(nums[:n])

is_identity = True
for i in range(n):
  for j in range(n):
    if i == j:
      if matrix[i][j] != 1:
        is_identity = False
        break
    else:
      if matrix[i][j] != 0:
        is_identity = False
        break
  if not is_identity:
    break

if is_identity:
  print("Identity Matrix")
else:
  print("Not Identity Matrix")