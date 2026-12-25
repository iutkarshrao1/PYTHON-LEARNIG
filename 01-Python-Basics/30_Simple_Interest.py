# Program to calculate simple interest

# Accept principal, rate and time
principal = float(input("Enter principal amount: "))
rate = float(input("Enter rate of interest: "))
time = float(input("Enter time in years: "))

# Formula: SI = (P * R * T) / 100
si = (principal * rate * time) / 100

# Calculate total amount
total_amount = principal + si

# Display results
print("Simple Interest =", si)
print("Total Amount =", total_amount)