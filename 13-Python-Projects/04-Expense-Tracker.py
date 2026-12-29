
transactions = []

def add_transaction():
    print("1. Income")
    print("2. Expense")

    choice = input("Choose type: ")
    category = input("Enter category: ")

    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be positive!")
            return
    except ValueError:
        print("Invalid amount!")
        return

    if choice == "1":
        transactions.append(("Income", category, amount))
    elif choice == "2":
        transactions.append(("Expense", category, amount))
    else:
        print("Invalid choice!")
        return

    print("Transaction added!")

def view_transactions():
    for t in transactions:
        print(t)

def summary():
    income = sum(t[2] for t in transactions if t[0] == "Income")
    expense = sum(t[2] for t in transactions if t[0] == "Expense")

    print("Total Income:", income)
    print("Total Expenses:", expense)
    print("Savings:", income - expense)

while True:
    print("\n--- EXPENSE TRACKER ---")
    print("1. Add Transaction")
    print("2. View Transactions")
    print("3. Summary")
    print("4. Exit")

    choice = input("Choice: ")

    if choice == "1":
        add_transaction()
    elif choice == "2":
        view_transactions()
    elif choice == "3":
        summary()
    elif choice == "4":
        break
    else:
        print("Invalid choice!")
