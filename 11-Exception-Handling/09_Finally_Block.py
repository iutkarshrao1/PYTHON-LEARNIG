# Using finally block

try:
    num = int(input("Enter a number: "))

    print("Number:", num)

except ValueError:
    print("Invalid number.")

finally:
    # This block always executes
    print("Finally block executed.")