# Viết class BankAccount (gửi tiền, rút tiền, xem số dư).
class BankAccount:
    def __init__(self,name, balance):
        self.balance = balance
        self.name = name

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Số dư không đủ để rút.")
        elif amount < 0:
            print("Số tiền rút phải lớn hơn 0.")
        else:
            self.balance -= amount
            print(f"Đã rút {amount}. Số dư còn lại: {self.balance}")
    def check_balance(self):
        print(f"Số dư còn lần: {self.balance}")

sv = BankAccount("Nguyen Van A", 1000)
sv.deposit(500)
sv.withdraw(600)
sv.check_balance()