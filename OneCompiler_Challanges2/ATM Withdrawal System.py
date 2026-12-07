balance=int(input())
withdraw_amount=int(input())
if withdraw_amount <= 0:
  print("Invalid withdrawal amount")
elif withdraw_amount % 100 !=0:
  print("Withdrawal amount must be a multiple of 100")
elif withdraw_amount > balance:
  print("Insufficient balance")
elif balance - withdraw_amount < 1000:
  print("Minimum balance of Rs. 1000 must be maintained")
else:
  balance=balance - withdraw_amount
  print("Remaining Balance:", balance)