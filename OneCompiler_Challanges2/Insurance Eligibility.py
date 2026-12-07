age = int(input().strip())
if 18 <= age <= 30:
    print("Premium: Rs. 5000")
elif 31 <= age <= 45:
    print("Premium: Rs. 7000")
elif 46 <= age <= 60:
    print("Premium: Rs. 10000")
else:
    print("Not Eligible")