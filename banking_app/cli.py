import getpass
from banking_app.auth import AuthService
from banking_app.bank import BankService
from banking_app.models import User

class BankingCLI:
    def __init__(self, auth_service: AuthService, bank_service: BankService):
        self.auth_service = auth_service
        self.bank_service = bank_service
        self.current_user: User = None

    def run(self):
        print("==========================================")
        print("      WELCOME TO PYTHON CLI BANKING       ")
        print("==========================================")
        
        while True:
            if not self.current_user:
                self._show_auth_menu()
            else:
                self._show_main_menu()

    def _show_auth_menu(self):
        print("\n--- Authentication Menu ---")
        print("1. Login")
        print("2. Register")
        print("3. Exit")
        choice = input("Select an option (1-3): ").strip()

        if choice == "1":
            username = input("Username: ").strip()
            password = getpass.getpass("Password: ")
            user = self.auth_service.authenticate_user(username, password)
            if user:
                self.current_user = user
                print(f"\nWelcome back, {user.username}!")
            else:
                print("\n[Error] Invalid username or password.")
        elif choice == "2":
            username = input("Choose Username: ").strip()
            password = getpass.getpass("Choose Password (min 6 chars): ")
            success, msg = self.auth_service.register_user(username, password)
            print(f"\n[{'Success' if success else 'Error'}] {msg}")
        elif choice == "3":
            print("\nThank you for using Python CLI Banking. Goodbye!")
            exit(0)
        else:
            print("\n[Error] Invalid option. Please enter 1, 2, or 3.")

    def _show_main_menu(self):
        print(f"\n--- Main Menu (Logged in as: {self.current_user.username}) ---")
        print("1. View My Accounts")
        print("2. Create New Account")
        print("3. Deposit Funds")
        print("4. Withdraw Funds")
        print("5. Transfer Funds")
        print("6. View Transaction History")
        print("7. Logout")
        choice = input("Select an option (1-7): ").strip()

        if choice == "1":
            self._view_accounts()
        elif choice == "2":
            self._create_account()
        elif choice == "3":
            self._deposit()
        elif choice == "4":
            self._withdraw()
        elif choice == "5":
            self._transfer()
        elif choice == "6":
            self._view_history()
        elif choice == "7":
            self.current_user = None
            print("\nLogged out successfully.")
        else:
            print("\n[Error] Invalid option. Please enter 1-7.")

    def _view_accounts(self):
        accounts = self.bank_service.get_user_accounts(self.current_user.username)
        print("\n--- Your Bank Accounts ---")
        if not accounts:
            print("You have no accounts yet.")
            return

        for acc in accounts:
            print(f"Account Number: {acc.account_number} | Type: {acc.account_type} | Balance: ${acc.balance:.2f}")

    def _create_account(self):
        print("\n--- Create Account ---")
        print("1. Checking")
        print("2. Savings")
        choice = input("Select account type (1-2): ").strip()
        
        acc_type = "Checking" if choice == "1" else "Savings" if choice == "2" else None
        if not acc_type:
            print("[Error] Invalid account type selected.")
            return

        success, msg, _ = self.bank_service.create_account(self.current_user.username, acc_type)
        print(f"\n[{'Success' if success else 'Error'}] {msg}")

    def _deposit(self):
        print("\n--- Deposit Funds ---")
        acc_num = input("Enter Account Number: ").strip()
        account = self.bank_service.get_account(acc_num)
        if not account or account.username != self.current_user.username:
            print("[Error] Account not found or does not belong to you.")
            return

        try:
            amount = float(input("Enter amount to deposit ($): "))
        except ValueError:
            print("[Error] Invalid amount format.")
            return

        success, msg = self.bank_service.deposit(acc_num, amount)
        print(f"\n[{'Success' if success else 'Error'}] {msg}")

    def _withdraw(self):
        print("\n--- Withdraw Funds ---")
        acc_num = input("Enter Account Number: ").strip()
        account = self.bank_service.get_account(acc_num)
        if not account or account.username != self.current_user.username:
            print("[Error] Account not found or does not belong to you.")
            return

        try:
            amount = float(input("Enter amount to withdraw ($): "))
        except ValueError:
            print("[Error] Invalid amount format.")
            return

        success, msg = self.bank_service.withdraw(acc_num, amount)
        print(f"\n[{'Success' if success else 'Error'}] {msg}")

    def _transfer(self):
        print("\n--- Transfer Funds ---")
        source_acc = input("Enter Source Account Number: ").strip()
        account = self.bank_service.get_account(source_acc)
        if not account or account.username != self.current_user.username:
            print("[Error] Source account not found or does not belong to you.")
            return

        target_acc = input("Enter Target Account Number: ").strip()
        try:
            amount = float(input("Enter amount to transfer ($): "))
        except ValueError:
            print("[Error] Invalid amount format.")
            return

        success, msg = self.bank_service.transfer(source_acc, target_acc, amount)
        print(f"\n[{'Success' if success else 'Error'}] {msg}")

    def _view_history(self):
        print("\n--- Transaction History ---")
        acc_num = input("Enter Account Number: ").strip()
        account = self.bank_service.get_account(acc_num)
        if not account or account.username != self.current_user.username:
            print("[Error] Account not found or does not belong to you.")
            return

        transactions = self.bank_service.get_transaction_history(acc_num)
        if not transactions:
            print("No transactions found for this account.")
            return

        print(f"\nTransactions for {acc_num}:")
        for tx in transactions:
            print(f"[{tx.timestamp}] {tx.tx_type} | ID: {tx.transaction_id} | From: {tx.source_account} -> To: {tx.target_account} | Amount: ${tx.amount:.2f}")
