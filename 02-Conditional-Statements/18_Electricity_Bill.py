# Program to calculate electricity bill

units = float(input("Enter electricity units: "))

# Check whether units are valid
if units < 0:
    print("Invalid units")

else:
    # Calculate bill according to unit slabs
    if units <= 100:
        bill = units * 3

    elif units <= 200:
        bill = (100 * 3) + (units - 100) * 5

    else:
        bill = (100 * 3) + (100 * 5) + (units - 200) * 7

    # Display total bill
    print("Electricity Bill =", bill)