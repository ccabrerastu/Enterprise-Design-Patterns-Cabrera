from abc import ABC, abstractmethod

class Account(ABC):
    def __init__(self, account_number: int, balance: float = 0.0):
        self.account_number = account_number
        self.balance = balance

    @abstractmethod
    def deposit(self, amount: float):
        pass

    @abstractmethod
    def withdraw(self, amount: float):
        pass

    def get_balance(self) -> float:
        return self.balance
