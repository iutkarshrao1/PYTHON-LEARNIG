
accounts = {}

def create_account():
    acc = input("Account Number: ")
    if acc in accounts:
        print("Account already exists!")
        return

    name = input("Account Holder Name: ")
    accounts[acc] = {"name": name, "balance": 0}
    print("Account created!")

def deposit():
    acc = input("Account Number: ")
    if acc in accounts:
        amount = float(input("Deposit Amount: "))
        if amount > 0:
            accounts[acc]["balance"] += amount
            print("Deposit successful!")
        else:
            print("Invalid amount!")
    else:
        print("Account not found!")

def withdraw():
    acc = input("Account Number: ")
    if acc in accounts:
        amount = float(input("Withdraw Amount: "))
        if 0 < amount <= accounts[acc]["balance"]:
            accounts[acc]["balance"] -= amount
            print("Withdrawal successful!")
        else:
            print("Insufficient balance or invalid amount!")
    else:
        print("Account not found!")

def check_balance():
    acc = input("Account Number: ")
    if acc in accounts:
        print("Name:", accounts[acc]["name"])
        print("Balance:", accounts[acc]["balance"])
    else:
        print("Account not found!")

while True:
    print("\n--- BANKING SYSTEM ---")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Check Balance")
    print("5. Exit")

    choice = input("Choice: ")

    if choice == "1":
        create_account()
    elif choice == "2":
        deposit()
    elif choice == "3":
        withdraw()
    elif choice == "4":
        check_balance()
    elif choice == "5":
        break
    else:
        print("Invalid choice!")
