# Program to calculate shopping discount

amount = float(input("Enter shopping amount: "))

# Check shopping amount
if amount < 0:
    print("Invalid amount")

# Apply discount according to purchase amount
elif amount >= 5000:
    discount = amount * 0.20

elif amount >= 3000:
    discount = amount * 0.15

elif amount >= 1000:
    discount = amount * 0.10

else:
    discount = 0

# Calculate final amount
final_amount = amount - discount

# Display bill details
print("Shopping Amount =", amount)
print("Discount =", discount)
print("Final Amount =", final_amount)