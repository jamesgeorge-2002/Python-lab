# 39. Display bank details with withdraw, deposit, search features
class Bank:
    def __init__(self):
        self.accounts = {}
    
    def create_account(self, account_id, initial_balance):
        if account_id not in self.accounts:
            self.accounts[account_id] = initial_balance
            print(f"Account {account_id} created with balance ${initial_balance}")
        else:
            print(f"Account {account_id} already exists")
    
    def deposit(self, account_id, amount):
        if account_id in self.accounts:
            self.accounts[account_id] += amount
            print(f"Deposited ${amount}. New balance: ${self.accounts[account_id]}")
        else:
            print(f"Account {account_id} not found")
    
    def withdraw(self, account_id, amount):
        if account_id in self.accounts:
            if self.accounts[account_id] >= amount:
                self.accounts[account_id] -= amount
                print(f"Withdrew ${amount}. New balance: ${self.accounts[account_id]}")
            else:
                print("Insufficient balance")
        else:
            print(f"Account {account_id} not found")
    
    def search(self, account_id):
        if account_id in self.accounts:
            print(f"Account {account_id} - Balance: ${self.accounts[account_id]}")
        else:
            print(f"Account {account_id} not found")

bank = Bank()

while True:
    print("\n1. Create Account\n2. Deposit\n3. Withdraw\n4. Search\n5. Exit")
    choice = input("Enter choice: ")
    
    if choice == '1':
        acc_id = input("Enter account ID: ")
        balance = float(input("Enter initial balance: "))
        bank.create_account(acc_id, balance)
    elif choice == '2':
        acc_id = input("Enter account ID: ")
        amount = float(input("Enter deposit amount: "))
        bank.deposit(acc_id, amount)
    elif choice == '3':
        acc_id = input("Enter account ID: ")
        amount = float(input("Enter withdrawal amount: "))
        bank.withdraw(acc_id, amount)
    elif choice == '4':
        acc_id = input("Enter account ID: ")
        bank.search(acc_id)
    elif choice == '5':
        break
    else:
        print("Invalid choice")
