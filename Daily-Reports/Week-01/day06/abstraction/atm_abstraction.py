
from abc import ABC, abstractmethod

class ATM(ABC):

    @abstractmethod
    def withdraw(self, amount):
        pass


class BankATM(ATM):

    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount <= self.balance:
            self.balance -= amount
            print("Withdrawal successful")
            print("Remaining Balance:", self.balance)
        else:
            print("Insufficient balance")


atm = BankATM(10000)
atm.withdraw(2000)
