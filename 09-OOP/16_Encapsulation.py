# Create a class
class BankAccount:

    def __init__(self, balance):
        # Private attribute
        self.__balance = balance

    # Method to display balance
    def display_balance(self):
        print("Balance:", self.__balance)


# Create object
account = BankAccount(5000)

# Access balance through method
account.display_balance()
