# Advanced Python menu project
import math
import random
from datetime import datetime

while True:

    print("\n===== ADVANCED PYTHON MENU =====")
    print("1. Square Root")
    print("2. Random Number")
    print("3. Current Date and Time")
    print("4. Factorial")
    print("5. Exit")

    try:
        choice = int(input("Enter your choice: "))

        if choice == 1:

            num = float(input("Enter number: "))

            if num < 0:
                print("Cannot calculate square root of a negative number.")
            else:
                print("Square root:", math.sqrt(num))

        elif choice == 2:

            start = int(input("Enter starting number: "))
            end = int(input("Enter ending number: "))

            if start <= end:
                print("Random number:", random.randint(start, end))
            else:
                print("Invalid range.")

        elif choice == 3:

            print("Current date and time:", datetime.now())

        elif choice == 4:

            num = int(input("Enter a number: "))

            if num < 0:
                print("Factorial is not defined for negative numbers.")
            else:
                print("Factorial:", math.factorial(num))

        elif choice == 5:

            print("Thank you!")
            break

        else:
            print("Invalid choice.")

    except ValueError:
        print("Please enter valid input.")