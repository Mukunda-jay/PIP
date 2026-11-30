
class BankAccount:

    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
            print("Deposit Successful")

    def display_balance(self):
        print("Account Holder:", self.name)
        print("Balance:", self.__balance)


account = BankAccount("Rahul", 10000)

account.deposit(2000)
account.display_balance()
