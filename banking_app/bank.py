import uuid
from typing import List, Optional
from banking_app.models import Account, Transaction
from banking_app.storage import JSONStorage

class BankService:
    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def create_account(self, username: str, account_type: str) -> tuple[bool, str, Optional[Account]]:
        if account_type not in ["Checking", "Savings"]:
            return False, "Invalid account type. Must be 'Checking' or 'Savings'.", None

        users, accounts, transactions = self.storage.load_data()
        
        # Generate a unique account number
        account_number = f"ACC-{uuid.uuid4().hex[:8].upper()}"
        while any(a.account_number == account_number for a in accounts):
            account_number = f"ACC-{uuid.uuid4().hex[:8].upper()}"

        new_account = Account(
            account_number=account_number,
            username=username,
            account_type=account_type,
            balance=0.0
        )
        accounts.append(new_account)
        self.storage.save_data(users, accounts, transactions)
        return True, f"Account {account_number} ({account_type}) created successfully.", new_account

    def get_user_accounts(self, username: str) -> List[Account]:
        _, accounts, _ = self.storage.load_data()
        return [acc for acc in accounts if acc.username == username]

    def get_account(self, account_number: str) -> Optional[Account]:
        _, accounts, _ = self.storage.load_data()
        for acc in accounts:
            if acc.account_number == account_number:
                return acc
        return None

    def deposit(self, account_number: str, amount: float) -> tuple[bool, str]:
        if amount <= 0:
            return False, "Deposit amount must be greater than zero."

        users, accounts, transactions = self.storage.load_data()
        target_acc = None
        for acc in accounts:
            if acc.account_number == account_number:
                target_acc = acc
                break

        if not target_acc:
            return False, f"Account {account_number} not found."

        target_acc.balance += amount
        
        tx = Transaction(
            transaction_id=f"TXN-{uuid.uuid4().hex[:8].upper()}",
            source_account="SELF (Deposit)",
            target_account=account_number,
            amount=amount,
            tx_type="Deposit"
        )
        transactions.append(tx)
        
        self.storage.save_data(users, accounts, transactions)
        return True, f"Successfully deposited ${amount:.2f}. New balance: ${target_acc.balance:.2f}"

    def withdraw(self, account_number: str, amount: float) -> tuple[bool, str]:
        if amount <= 0:
            return False, "Withdrawal amount must be greater than zero."

        users, accounts, transactions = self.storage.load_data()
        target_acc = None
        for acc in accounts:
            if acc.account_number == account_number:
                target_acc = acc
                break

        if not target_acc:
            return False, f"Account {account_number} not found."

        if target_acc.balance < amount:
            return False, f"Insufficient funds. Current balance: ${target_acc.balance:.2f}"

        target_acc.balance -= amount
        
        tx = Transaction(
            transaction_id=f"TXN-{uuid.uuid4().hex[:8].upper()}",
            source_account=account_number,
            target_account="SELF (Withdrawal)",
            amount=amount,
            tx_type="Withdrawal"
        )
        transactions.append(tx)
        
        self.storage.save_data(users, accounts, transactions)
        return True, f"Successfully withdrew ${amount:.2f}. New balance: ${target_acc.balance:.2f}"

    def transfer(self, source_account_num: str, target_account_num: str, amount: float) -> tuple[bool, str]:
        if amount <= 0:
            return False, "Transfer amount must be greater than zero."
        if source_account_num == target_account_num:
            return False, "Cannot transfer funds to the same account."

        users, accounts, transactions = self.storage.load_data()
        
        source_acc = None
        target_acc = None
        for acc in accounts:
            if acc.account_number == source_account_num:
                source_acc = acc
            elif acc.account_number == target_account_num:
                target_acc = acc

        if not source_acc:
            return False, f"Source account {source_account_num} not found."
        if not target_acc:
            return False, f"Target account {target_account_num} not found."

        if source_acc.balance < amount:
            return False, f"Insufficient funds in source account. Current balance: ${source_acc.balance:.2f}"

        source_acc.balance -= amount
        target_acc.balance += amount

        tx = Transaction(
            transaction_id=f"TXN-{uuid.uuid4().hex[:8].upper()}",
            source_account=source_account_num,
            target_account=target_account_num,
            amount=amount,
            tx_type="Transfer"
        )
        transactions.append(tx)

        self.storage.save_data(users, accounts, transactions)
        return True, f"Successfully transferred ${amount:.2f} from {source_account_num} to {target_account_num}."

    def get_transaction_history(self, account_number: str) -> List[Transaction]:
        _, _, transactions = self.storage.load_data()
        return [
            tx for tx in transactions 
            if tx.source_account == account_number or tx.target_account == account_number
        ]
