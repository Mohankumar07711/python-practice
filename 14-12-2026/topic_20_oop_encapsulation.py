# Topic 20: OOP 7: Encapsulation
# Problem: Demonstrate encapsulation by making an attribute private (__balance) and accessing it through public getter/setter methods.

class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner          # public attribute
        self.__balance = balance    # private attribute (encapsulated)

    def get_balance(self):          # getter
        return self.__balance

    def set_balance(self, amount):  # setter
        if amount >= 0:
            self.__balance = amount
        else:
            print("Balance cannot be negative")


# Create an account
account = BankAccount("Alice", 1000)
print("Owner:", account.owner)
print("Balance:", account.get_balance())

# Update balance via setter
account.set_balance(1500)
print("Updated Balance:", account.get_balance())
