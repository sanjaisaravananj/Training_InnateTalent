customer_age = int(input())
ticket_price = int(input())
if customer_age < 12:
  Discount = ticket_price * 0.50
elif customer_age <= 25 :
  Discount = ticket_price * 0.20
elif customer_age <= 59:
  Discount = ticket_price * 0.0
else:
    Discount = ticket_price * 0.30
final = ticket_price - Discount
print(f"Discount: Rs. {Discount}")
print(f"Final Ticket Price: Rs. {final}")
