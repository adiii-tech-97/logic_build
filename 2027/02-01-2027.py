Customer_Name = input("Enter cuestemer number")
units = int(input("Enter Your Electricity Bill"))

if units <= 100:
    bill = units * 5

elif units <= 200:
    bill = (100 * 5) + (units - 100)*7

else:
    bill = (100 * 5) + (200 * 7) + (units - 200) * 100


print("Customer Name:", Customer_Name)
print("Units Consumed:", units)
print("Total Electricity Bill: Rs.", bill)