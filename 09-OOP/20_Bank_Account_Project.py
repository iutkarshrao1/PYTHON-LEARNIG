# Create BankAccount class
class BankAccount:

    # Constructor
    def __init__(self, name, balance):

        self.name = name
        self.balance = balance

    # Deposit money
    def deposit(self, amount):

        if amount > 0:
            self.balance += amount
            print("Amount deposited successfully.")
        else:
            print("Enter a valid amount.")

    # Withdraw money
    def withdraw(self, amount):

        if amount <= 0:
            print("Enter a valid amount.")

        elif amount > self.balance:
            print("Insufficient balance.")

        else:
            self.balance -= amount
            print("Amount withdrawn successfully.")

    # Check balance
    def check_balance(self):
        print("Account holder:", self.name)
        print("Current balance:", self.balance)


# Create account
name = input("Enter account holder name: ")
account = BankAccount(name, 5000)

# Display menu
while True:

    print("\n----- BANK MENU -----")
    print("1. Deposit")
    print("2. Withdraw")
    print("3. Check Balance")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        amount = float(input("Enter deposit amount: "))
        account.deposit(amount)

    elif choice == "2":
        amount = float(input("Enter withdrawal amount: "))
        account.withdraw(amount)

    elif choice == "3":
        account.check_balance()

    elif choice == "4":
        print("Thank you for using our bank system.")
        break

    else:
        print("Invalid choice.")