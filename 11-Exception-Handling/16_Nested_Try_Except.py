# Using try-except inside another try block

try:
    num = int(input("Enter a number: "))

    try:
        result = 100 / num
        print("Result:", result)

    except ZeroDivisionError:
        print("Cannot divide by zero.")

except ValueError:
    print("Please enter a valid number.")