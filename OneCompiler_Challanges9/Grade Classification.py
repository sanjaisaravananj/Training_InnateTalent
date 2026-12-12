
n = int(input())

students = {}

for i in range(n):
    name, mark = input().split()
    students[name] = int(mark)

passed = set()
failed = set()

for name, mark in students.items():
    if mark >= 50:
        passed.add(name)
    else:
        failed.add(name)

passed = sorted(passed)
failed = sorted(failed)

print("Passed: {" + ", ".join("'" + name + "'" for name in passed) + "}")
print("Failed: {" + ", ".join("'" + name + "'" for name in failed) + "}")
