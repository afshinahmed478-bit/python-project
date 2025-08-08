print("Welcome to Discount System")

#Input Section
personName=input("Enter Your Name")
storeName=input("Enter Store name")
bike=input("Bike pe gaye ya nahi? (yes/no")
productCount=int(input("Kitni Products khareedi hain?"))

totalPrice=0
for i in range(productCount):
    price=float(input(f"Enter Price of product{i+1}"))
    totalPrice+=price

#Discoumt Calculation
if totalPrice<=15000:
    discount=25
elif totalPrice<=25000:
    discount=35
elif totalPrice<=50000:
    discount=75
elif totalPrice==78000:
    discount=78
elif totalPrice>78000:
    discount=85
else:
    discount=0

discountAmount=totalPrice*discount/100
finalPrice=totalPrice-discountAmount

#Output Section
print("\n====BILL SUMMARY====")
print("Customer Name:",personName)
print("Store Name:",storeName)
print("Total Products:",productCount)
print("Total Price:",totalPrice)
print("Discount Amount:",discount,"%")
print("Final Price:",finalPrice)



