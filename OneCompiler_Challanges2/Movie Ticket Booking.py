age = int(input())
price = float(input())

if age < 12:
    discount = 50
elif age <= 25:
    discount = 20
elif age <= 59:
    discount = 0
else:
    discount = 30

discount_amount = price * discount / 100
final_price = price - discount_amount

print(f"Discount: Rs. {discount_amount:.1f}")
print(f"Final Ticket Price: Rs. {final_price:.1f}")