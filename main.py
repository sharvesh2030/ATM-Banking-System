class ATM:
    def __init__(self, name, pin, balance=5000):
        self.name = name
        self.pin = pin
        self.balance = balance
        self.transactions = []

    def check_balance(self):
        print(f"\nAvailable Balance: Rs.{self.balance: .2f}")

    def deposit(self):
        amount = float(input("Enter deposit amount: Rs."))

        if amount > 0:
            self.balance += amount
            self.transactions.append(f"Deposited: Rs.{amount: .2f}")
            print("Amount deposited successfully!")
        else:
            print("Enter a valid amount.")

    def withdraw(self):
        amount = float(input("Enter withdrawal amount: Rs."))

        if amount <= 0:
            print("Enter a valid amount.")
        elif amount > self.balance:
            print("Insufficient balance!")
        else:
            self.balance -= amount
            self.transactions.append(f"Withdrawn: Rs.{amount:.2f}")
            print("Please collect your cash.")

    def mini_statement(self):
        print("\n----- MINI STATEMENT -----")
        print("Account Holder:", self.name)

        if self.transactions:
            for transaction in self.transactions:
                print(transaction)
        else:
            print("No transactions yet.")

        self.check_balance()

    def change_pin(self):
        old_pin = input("Enter current PIN: ")

        if old_pin == self.pin:
            new_pin = input("Enter new 4-digit PIN: ")

            if new_pin.isdigit() and len(new_pin) == 4:
                self.pin = new_pin
                print("PIN changed successfully!")
            else:
                print("PIN must contain exactly 4 digits.")
        else:
            print("Incorrect current PIN.")


# Create account
account = ATM("Sharvesh", "1234")

# Login
entered_pin = input("Enter your ATM PIN: ")

if entered_pin == account.pin:
    print(f"\nWelcome, {account.name}!")

    while True:
        print("\n===== ATM MENU =====")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Mini Statement")
        print("5. Change PIN")
        print("6. Exit")

        choice = input("Choose an option (1-6): ")

        if choice == "1":
            account.check_balance()
        elif choice == "2":
            account.deposit()
        elif choice == "3":
            account.withdraw()
        elif choice == "4":
            account.mini_statement()
        elif choice == "5":
            account.change_pin()
        elif choice == "6":
            print("Thank you for using our ATM!")
            break
        else:
            print("Invalid choice. Please try again.")
else:
    print("Incorrect PIN. Access denied.")
