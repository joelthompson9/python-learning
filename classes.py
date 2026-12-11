class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
    def deposit(self, amt):
        self.balance += amt
        return self.balance
    def withdraw(self, amt):
        if amt > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amt
        return self.balance

acc = BankAccount("Alice", 100)
print(acc.deposit(50), acc.withdraw(30))
