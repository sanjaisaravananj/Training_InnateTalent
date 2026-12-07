deposit_amount = int(input())
if deposit_amount > 500000:
  annual = deposit_amount * 0.08
elif deposit_amount >= 200000:
  annual = deposit_amount * 0.06
elif deposit_amount >= 50000:
  annual = deposit_amount * 0.04
else:
  annual = deposit_amount * 0.02
mature = deposit_amount + annual
print(f"Annual Interest: Rs. {annual:.2f}")
print(f"Maturity Amount: Rs. {mature:.2f}")