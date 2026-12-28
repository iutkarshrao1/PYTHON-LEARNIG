# Using else with try-except

try:
    num = int(input("Enter a number: "))

except ValueError:
    print("Invalid input.")

else:
    # Runs only when no error occurs
    print("You entered:", num)
    print("Program completed successfully.")