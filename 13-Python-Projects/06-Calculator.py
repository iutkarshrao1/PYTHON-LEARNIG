
while True:
    print("\n===== CALCULATOR =====")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Exit")

    choice = input("Enter Choice: ")

    if choice == "7":
        print("Calculator Closed!")
        break

    if choice not in ["1", "2", "3", "4", "5", "6"]:
        print("Invalid choice!")
        continue

    try:
        a = float(input("Enter First Number: "))
        b = float(input("Enter Second Number: "))
    except ValueError:
        print("Please enter valid numbers!")
        continue

    if choice == "1":
        print("Result:", a + b)

    elif choice == "2":
        print("Result:", a - b)

    elif choice == "3":
        print("Result:", a * b)

    elif choice == "4":
        if b != 0:
            print("Result:", a / b)
        else:
            print("Cannot divide by zero!")

    elif choice == "5":
        if b != 0:
            print("Result:", a % b)
        else:
            print("Cannot divide by zero!")

    elif choice == "6":
        print("Result:", a ** b)
