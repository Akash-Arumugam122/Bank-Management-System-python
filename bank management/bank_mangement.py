class BankAccount:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("✅ Amount deposited successfully")
        else:
            print("❌ Invalid amount")

    def withdraw(self, amount):
        if amount <= 0:
            print("❌ Invalid amount")
        elif amount > self.balance:
            print("❌ Insufficient balance")
        else:
            self.balance -= amount
            print("✅ Amount withdrawn successfully")

    def display(self):
        print("\n--- Account Details ---")
        print("Account No:", self.acc_no)
        print("Name      :", self.name)
        print("Balance   :", self.balance)


class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self):
        acc_no = input("Enter Account Number: ")
        if acc_no in self.accounts:
            print("❌ Account already exists")
            return
        name = input("Enter Name: ")
        balance = float(input("Enter Initial Balance: "))
        self.accounts[acc_no] = BankAccount(acc_no, name, balance)
        print("✅ Account created successfully")

    def view_account(self):
        acc_no = input("Enter Account Number: ")
        if acc_no in self.accounts:
            self.accounts[acc_no].display()
        else:
            print("❌ Account not found")

    def deposit_money(self):
        acc_no = input("Enter Account Number: ")
        if acc_no in self.accounts:
            amount = float(input("Enter amount to deposit: "))
            self.accounts[acc_no].deposit(amount)
        else:
            print("❌ Account not found")

    def withdraw_money(self):
        acc_no = input("Enter Account Number: ")
        if acc_no in self.accounts:
            amount = float(input("Enter amount to withdraw: "))
            self.accounts[acc_no].withdraw(amount)
        else:
            print("❌ Account not found")


def main():
    bank = Bank()

    while True:
        print("\n=== BANK MANAGEMENT SYSTEM ===")
        print("1. Create Account")
        print("2. View Account")
        print("3. Deposit Money")
        print("4. Withdraw Money")
        print("5. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            bank.create_account()
        elif choice == '2':
            bank.view_account()
        elif choice == '3':
            bank.deposit_money()
        elif choice == '4':
            bank.withdraw_money()
        elif choice == '5':
            print("Thank you for using Bank Management System")
            break
        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()
