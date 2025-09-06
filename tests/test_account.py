import pytest
from src.models.account import Account

class DummyAccount(Account):
    def deposit(self, amount: float):
        self.balance += amount

    def withdraw(self, amount: float):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount

def test_deposit():
    acc = DummyAccount(1, 0)
    acc.deposit(100)
    assert acc.get_balance() == 100

def test_withdraw():
    acc = DummyAccount(1, 200)
    acc.withdraw(50)
    assert acc.get_balance() == 150

def test_withdraw_insufficient_funds():
    acc = DummyAccount(1, 50)
    with pytest.raises(ValueError):
        acc.withdraw(100)
