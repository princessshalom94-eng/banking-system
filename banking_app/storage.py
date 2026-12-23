import json
import os
from typing import Dict, List, Any
from banking_app.models import User, Account, Transaction

class JSONStorage:
    def __init__(self, filepath: str = "data/bank_data.json"):
        self.filepath = filepath
        self._ensure_file()

    def _ensure_file(self):
        directory = os.path.dirname(self.filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
        if not os.path.exists(self.filepath):
            self.save_data([], [], [])

    def load_data(self) -> tuple[List[User], List[Account], List[Transaction]]:
        if not os.path.exists(self.filepath):
            return [], [], []
        
        try:
            with open(self.filepath, "r", encoding="utf-8") as f:
                data = json.load(f)
                users = [User.from_dict(u) for u in data.get("users", [])]
                accounts = [Account.from_dict(a) for a in data.get("accounts", [])]
                transactions = [Transaction.from_dict(t) for t in data.get("transactions", [])]
                return users, accounts, transactions
        except (json.JSONDecodeError, IOError):
            return [], [], []

    def save_data(self, users: List[User], accounts: List[Account], transactions: List[Transaction]):
        data = {
            "users": [u.to_dict() for u in users],
            "accounts": [a.to_dict() for a in accounts],
            "transactions": [t.to_dict() for t in transactions]
        }
        directory = os.path.dirname(self.filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory, exist_ok=True)
            
        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
