# Program to create a menu-driven calculator using while loop

# Run the menu until the user chooses Exit
while True:

    # Display calculator menu
    print("\n--- Calculator Menu ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Exit")

    # Accept user's choice
    choice = int(input("Enter your choice: "))

    # Exit the program
    if choice == 5:
        print("Calculator Closed")
        break

    # Accept two numbers
    if choice >= 1 and choice <= 4:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        # Perform operation based on choice
        if choice == 1:
            print("Addition =", a + b)

        elif choice == 2:
            print("Subtraction =", a - b)

        elif choice == 3:
            print("Multiplication =", a * b)

        elif choice == 4:
            if b != 0:
                print("Division =", a / b)
            else:
                print("Cannot divide by zero")

    else:
        print("Invalid Choice")