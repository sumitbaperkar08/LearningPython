class Account:
    def __init__(self,AccountNo,Balance,Password=None):
        self.AccountNo = AccountNo
        self.Balance = Balance
        # Creating a private attribute for Password
        self.__Password = Password

    # Method to get the password
    def get_password(self):
        return self.__Password

    def get_balance(self):
        return self.Balance

Acc1 = Account("123456789", 1000, "securepassword")
print(f"Account No: {Acc1.AccountNo}")
print(f"Initial Balance: {Acc1.get_balance()}")

try:
    print(Acc1.__Password)  # This will raise an error since __Password is private
except AttributeError:
    print("Cannot access private attribute '__Password' directly.")

print(f"Password: {Acc1.get_password()}")  # Accessing private attribute through a method