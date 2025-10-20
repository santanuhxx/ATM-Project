class AtmMachine:
    def __init__(self):
     self.pin = ""
     self.balance = 0
     self.menu()
     
    def menu(self):
        user_input = input("""
        Welcome to ATM Machine!
        1. Create Pin
        2. Deposit
        3. Withdraw
        4. Check Balance
        5. Exit
        """)
        if user_input == "1":
            self.create_pin()
        elif user_input == "2":
            self.deposit()
        elif user_input == "3":
            self.withdraw()
        elif user_input == "4":
            self.check_balance()
        elif user_input == "5":
            print("Thank you for using the ATM Machine.")
            return
        else:
            print("Invalid option selected.")
        self.menu()

    def create_pin(self):
        self.pin = input("Enter a new 4-digit PIN: ")
        if len(self.pin) == 4 and self.pin.isdigit():
            print("PIN created successfully.")
        else:
            print("Invalid PIN. Please try again.")
            self.create_pin()
    def deposit(self):
        entered_pin = input("Enter your PIN: ")
        if entered_pin == self.pin:
            amount = float(input("Enter amount to deposit: "))
            if amount > 0:
                self.balance += amount
                print(f"Deposited: ${amount:.2f}")
            else:
                print("Invalid amount. Please try again.")
        else:
            print("Incorrect PIN.")
    def withdraw(self):
        entered_pin = input("Enter your PIN: ")
        if entered_pin == self.pin:
            amount = float(input("Enter amount to withdraw: "))
            if 0 < amount <= self.balance:
                self.balance -= amount
                print(f"Withdrew: ${amount:.2f}")
            else:
                print("Insufficient balance or invalid amount.")
        else:
            print("Incorrect PIN.")
    def check_balance(self):
        entered_pin = input("Enter your PIN: ")
        if entered_pin == self.pin:
            print(f"Current balance: ${self.balance:.2f}")
        else:
            print("Incorrect PIN.")
    