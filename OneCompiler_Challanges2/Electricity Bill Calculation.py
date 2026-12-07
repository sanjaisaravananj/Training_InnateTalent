units = int (input())
amount = 0

if units >0 and units<= 100:
  amount = units * 2
elif units >=101 and units<= 200:
  amount = 200 + (units-100)*3
elif units >=201 and units<= 300:
  amount = 200 + 300 +(units-200)*5
else:
  amount = 200 + 300 +500 +(units-300)*7
  
print (f"Electricity Bill: Rs. {amount}")