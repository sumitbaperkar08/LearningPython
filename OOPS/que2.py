class Account:
    def __init__(self,AccountNo,Balance):
        self.AccountNo = AccountNo
        self.Balance = Balance

    def deposit(self, amount):
        self.Balance += amount
        print(f"Deposited: {amount}")

    def withdraw(self, amount):
        if amount > self.Balance:
            print("Insufficient funds")
        else:
            self.Balance -= amount
            print(f"Withdrawn: {amount}")

    def get_balance(self):
        return self.Balance
    
Acc1 = Account("123456789", 1000)
print(f"Account No: {Acc1.AccountNo}")
print(f"Initial Balance: {Acc1.get_balance()}")
Acc1.deposit(500)
print(f"Balance after deposit: {Acc1.get_balance()}")
Acc1.withdraw(300)
print(f"Balance after withdrawal: {Acc1.get_balance()}")
Acc1.withdraw(1500)  # Attempt to withdraw more than balance
print(f"Final Balance: {Acc1.get_balance()}")