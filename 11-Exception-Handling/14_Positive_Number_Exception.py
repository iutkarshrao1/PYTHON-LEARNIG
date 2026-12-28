# Checking whether a number is positive

try:
    num = int(input("Enter a number: "))

    if num <= 0:
        raise ValueError("Number must be positive.")

    print("Positive number:", num)

except ValueError as error:
    print("Error:", error)