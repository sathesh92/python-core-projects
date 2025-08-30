import json
from models import user
from datetime import datetime
import os
DATA_FILE = 'users.json'
users = {}
def load_users():
    try:
        with open(DATA_FILE, 'r') as f:
            data = json.load(f)
            for username, info in data.items():
                usr = user(username, info['password'], info['balance'])
                usr.created_at = info['created_at']
                usr.transactions = info.get('transactions', [])
                users[username] = usr
    except FileNotFoundError:
        return {}
def save_users():
    data = {}
    for username, usr in users.items():
        data[username] = {
            'password': usr.password,
            'balance': usr.balance,
            'created_at': usr.created_at,
            'transactions': usr.transactions
        }
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)
def main():
    load_users()
    while True:
        print("\n1. Create Account\n2. Login\n3. Exit")
        choice = input("Choose an option: ")
        if choice == '1':
            username = input("Enter username: ")
            if username in users:
                print("Username already exists.")
                continue
            password = input("Enter password: ")
            users[username] = user(username, password)
            save_users()
            print("Account created successfully.")
        elif choice == '2':
            username = input("Enter username: ")
            password = input("Enter password: ")
            usr = users.get(username)
            if not usr or usr.password != password:
                print("Invalid credentials.")
                continue
            print(f"Welcome {username}!")
            while True:
                print("\n1. Deposit\n2. Withdraw\n3. Transfer\n4. View Balance\n5. View Transactions\n6. Logout")
                action = input("Choose an action: ")
                if action == '1':
                    amount = float(input("Enter amount to deposit: "))
                    usr.deposit(amount)
                    save_users()
                    print(f"Deposited {amount}. New balance: {usr.get_balance()}")
                elif action == '2':
                    amount = float(input("Enter amount to withdraw: "))
                    try:
                        usr.withdraw(amount)
                        save_users()
                        print(f"Withdrew {amount}. New balance: {usr.get_balance()}")
                    except ValueError as e:
                        print(e)
                elif action == '3':
                    recipient_name = input("Enter recipient username: ")
                    recipient = users.get(recipient_name)
                    if not recipient:
                        print("Recipient not found.")
                        continue
                    amount = float(input("Enter amount to transfer: "))
                    try:
                        usr.transfer(amount, recipient)
                        save_users()
                        print(f"Transferred {amount} to {recipient_name}. New balance: {usr.get_balance()}")
                    except ValueError as e:
                        print(e)
                elif action == '4':
                    print(f"Current balance: {usr.get_balance()}")
                elif action == '5':
                    transactions = usr.get_transaction_history()
                    for t in transactions:
                        print(t)
                elif action == '6':
                    break
                else:
                    print("Invalid action.")
        elif choice == '3':
            break
        else:
            print("Invalid option.")
if __name__ == "__main__":
    main()