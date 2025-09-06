from src.models.customer import Customer
from src.models.checking_account import CheckingAccount

class BankService:
    def __init__(self):
        self.customers = {}
        self.accounts = {}

    def create_customer(self, customer_id: int, name: str) -> Customer:
        customer = Customer(customer_id, name)
        self.customers[customer_id] = customer
        return customer

    def create_account(self, account_number: int, customer_id: int) -> CheckingAccount:
        if customer_id not in self.customers:
            raise ValueError("Customer does not exist")
        account = CheckingAccount(account_number)
        self.accounts[account_number] = account
        return account

    def deposit(self, account_number: int, amount: float):
        account = self.accounts.get(account_number)
        if not account:
            raise ValueError("Account not found")
        account.deposit(amount)

    def withdraw(self, account_number: int, amount: float):
        account = self.accounts.get(account_number)
        if not account:
            raise ValueError("Account not found")
        account.withdraw(amount)
