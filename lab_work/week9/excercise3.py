class BankAccount:
    def __init__(self, name: str, balance: float | None = None) -> None:
        self.name = name
        self.balance = balance or 0

    def deposit(self, amount):
        self.balance += amount
        return f'{amount} has been deposited. Current balance now: {self.balance}'

    def withdraw(self, amount):
        self.balance -= amount
        return f'{amount} has been withdrawn. Current balance now: {self.balance}'

    def check_balance(self):
        return f'The current balance is {self.balance}'

    def display_info(self):
        return f'Hello {self.name}. Your current balance is {self.balance}'

account1 = BankAccount('Patryk')
account2 = BankAccount('Lewis')

print(account1.check_balance())
print(account1.deposit(15))
print(account1.withdraw(10))
print(account1.display_info())

print(account2.check_balance())
print(account2.deposit(30))
print(account2.withdraw(50))
print(account2.display_info())
