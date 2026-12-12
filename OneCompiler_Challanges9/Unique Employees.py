n = int(input().strip())
employees = {}

for _ in range(n):
    parts = input().split()
    if len(parts) >= 2:
        employees[parts[0]] = parts[1]

unique_names = list(dict.fromkeys(employees.values()))

if not unique_names:
    print("set()")
else:
    formatted = ", ".join(f"'{name}'" for name in unique_names)
    print(f"{{{formatted}}}")