
n = int(input())
if n <= 2:
    fee = n * 30
elif n <= 5:
    fee = (2 * 30) + (n - 2) * 50
else:
    fee = (2 * 30) + (3 * 50) + (n - 5) * 40
print(f"Parking Fee: Rs. {fee}")