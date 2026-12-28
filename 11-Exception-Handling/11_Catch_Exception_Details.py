# Displaying exception details

try:
    num = int(input("Enter a number: "))

    result = 100 / num

    print("Result:", result)

except Exception as error:
    # Displays the actual error message
    print("An error occurred:", error)