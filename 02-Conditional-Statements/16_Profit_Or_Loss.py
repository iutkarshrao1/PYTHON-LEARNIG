# Program to calculate profit or loss

# Accept cost price and selling price
cp = float(input("Enter cost price: "))
sp = float(input("Enter selling price: "))

# Compare selling price with cost price
if cp < 0 or sp < 0:
    print("Invalid price")

elif sp > cp:
    profit = sp - cp
    print("Profit =", profit)

elif cp > sp:
    loss = cp - sp
    print("Loss =", loss)

else:
    print("No Profit No Loss")