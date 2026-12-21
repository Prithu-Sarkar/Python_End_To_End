from dataclasses import dataclass


@dataclass(frozen=True)
class Transaction:
    """One immutable transaction record."""
    customer_id: str
    amount: float
    category: str = "general"

    def __post_init__(self):
        if not self.customer_id:
            raise ValueError("customer_id cannot be empty")
        if self.amount < 0:
            raise ValueError("amount cannot be negative")
        if not self.category:
            raise ValueError("category cannot be empty")


class Account:
    """A simple account whose balance can only change through deposit/withdraw."""
    bank_name = "Example Bank"

    def __init__(self, owner, balance=0.0):
        if balance < 0:
            raise ValueError("opening balance cannot be negative")
        self.owner = owner
        self._balance = float(balance)

    @property
    def balance(self):
        return self._balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("deposit must be positive")
        self._balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("withdrawal must be positive")
        if amount > self._balance:
            raise ValueError("insufficient funds")
        self._balance -= amount

    def __repr__(self):
        return f"Account(owner={self.owner!r}, balance={self._balance})"
