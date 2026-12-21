# Topic 14: OOP 1: Classes & Objects
# New Problem: Create a BankAccount class with attributes account_holder and balance,
# and methods to deposit money, withdraw money, and display account details.

class BankAccount:
    def __init__(self, account_holder, balance=0.0):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Invalid withdrawal amount or insufficient balance.")

    def display_details(self):
        print("Account Holder:", self.account_holder)
        print("Current Balance:", self.balance)


# Create an object of the BankAccount class
my_account = BankAccount("Alice", 1000.0)
my_account.display_details()
my_account.deposit(500.0)
my_account.withdraw(200.0)
my_account.display_details()
