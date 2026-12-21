from txn_package.models import Transaction


class Ledger:
    """Stores validated transactions and answers simple questions about them."""

    def __init__(self):
        self._transactions = []

    def add(self, transaction):
        if not isinstance(transaction, Transaction):
            raise TypeError("Ledger only accepts Transaction objects")
        self._transactions.append(transaction)

    def __len__(self):
        return len(self._transactions)

    def __iter__(self):
        return iter(self._transactions)

    def total(self):
        return sum(t.amount for t in self._transactions)

    def total_by_category(self):
        totals = {}
        for t in self._transactions:
            totals[t.category] = totals.get(t.category, 0) + t.amount
        return totals

    def for_customer(self, customer_id):
        return [t for t in self._transactions if t.customer_id == customer_id]

    def __repr__(self):
        return f"Ledger(transactions={len(self)})"
