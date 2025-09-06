from src.services.bank_service import BankService

bank = BankService()

# Create customer
alice = bank.create_customer(1, "Alice")
bob = bank.create_customer(2, "Bob")

# Create accounts
alice_account = bank.create_account(1001, 1)
bob_account = bank.create_account(1002, 2)

# Transactions
bank.deposit(1001, 500)
bank.deposit(1002, 300)
bank.withdraw(1001, 200)

# Print balances
print(f"Alice's balance: ${alice_account.get_balance()}")
print(f"Bob's balance: ${bob_account.get_balance()}")
