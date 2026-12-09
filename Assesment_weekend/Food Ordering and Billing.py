total = 0
count = 0

while True:
    choice = int(input())

    if choice == 1:
        total += 120
        count += 1
    elif choice == 2:
        total += 250
        count += 1
    elif choice == 3:
        total += 100
        count += 1
    elif choice == 4:
        total += 80
        count += 1
    elif choice == 5:
        break

if total > 500:
    discount = total * 10 / 100
else:
    discount = 0

final_bill = total - discount

print("Total Items:", count)
print("Total Bill:", total)
print("Discount:", int(discount))
print("Final Bill:", int(final_bill))
