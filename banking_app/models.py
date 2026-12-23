import datetime
from dataclasses import dataclass, field
from typing import Dict, Any

@dataclass
class User:
    username: str
    password_hash: str
    salt: str
    created_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())

    def to_dict(self) -> Dict[str, Any]:
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "salt": self.salt,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'User':
        return cls(
            username=data["username"],
            password_hash=data["password_hash"],
            salt=data["salt"],
            created_at=data.get("created_at", datetime.datetime.now().isoformat())
        )

@dataclass
class Account:
    account_number: str
    username: str
    account_type: str  # "Checking" or "Savings"
    balance: float = 0.0
    created_at: str = field(default_factory=lambda: datetime.datetime.now().isoformat())

    def to_dict(self) -> Dict[str, Any]:
        return {
            "account_number": self.account_number,
            "username": self.username,
            "account_type": self.account_type,
            "balance": self.balance,
            "created_at": self.created_at
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Account':
        return cls(
            account_number=data["account_number"],
            username=data["username"],
            account_type=data["account_type"],
            balance=float(data["balance"]),
            created_at=data.get("created_at", datetime.datetime.now().isoformat())
        )

@dataclass
class Transaction:
    transaction_id: str
    source_account: str
    target_account: str
    amount: float
    tx_type: str  # "Deposit", "Withdrawal", "Transfer"
    timestamp: str = field(default_factory=lambda: datetime.datetime.now().isoformat())

    def to_dict(self) -> Dict[str, Any]:
        return {
            "transaction_id": self.transaction_id,
            "source_account": self.source_account,
            "target_account": self.target_account,
            "amount": self.amount,
            "tx_type": self.tx_type,
            "timestamp": self.timestamp
        }

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> 'Transaction':
        return cls(
            transaction_id=data["transaction_id"],
            source_account=data["source_account"],
            target_account=data["target_account"],
            amount=float(data["amount"]),
            tx_type=data["tx_type"],
            timestamp=data.get("timestamp", datetime.datetime.now().isoformat())
        )
