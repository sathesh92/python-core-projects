import json
from datetime import datetime

class user:
    def __init__(self, username, password ,balance=0.0):
        self.username = username
        self.password = password
        self.balance = balance
        self.transactions = []
        self.created_at = datetime.now().isoformat()

    def deposit(self, amount):
        self.balance += amount
        self.transactions.append({
            "type": "deposit",
            "amount": amount,
            "date": datetime.now().isoformat()
        })
    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        self.transactions.append({
            "type": "withdraw",
            "amount": amount,
            "date": datetime.now().isoformat()
        })

    def transfer(self, amount, recipient):
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        recipient.balance += amount
        self.transactions.append({
            "type": "transfer",
            "amount": amount,
            "to": recipient.username,
            "date": datetime.now().isoformat()
        })
        recipient.transactions.append({
            "type": "transfer",
            "amount": amount,
            "from": self.username,
            "date": datetime.now().isoformat()
        })
    def get_balance(self):
        return self.balance
    def get_transaction_history(self):
        return self.transactions