import hashlib
import secrets
from typing import Optional, List
from banking_app.models import User
from banking_app.storage import JSONStorage

class AuthService:
    def __init__(self, storage: JSONStorage):
        self.storage = storage

    def hash_password(self, password: str, salt: str) -> str:
        return hashlib.sha256((password + salt).encode("utf-8")).hexdigest()

    def register_user(self, username: str, password: str) -> tuple[bool, str]:
        if not username or not password:
            return False, "Username and password cannot be empty."
        if len(password) < 6:
            return False, "Password must be at least 6 characters long."

        users, accounts, transactions = self.storage.load_data()
        
        if any(u.username == username for u in users):
            return False, f"Username '{username}' already exists."

        salt = secrets.token_hex(16)
        password_hash = self.hash_password(password, salt)
        
        new_user = User(username=username, password_hash=password_hash, salt=salt)
        users.append(new_user)
        
        self.storage.save_data(users, accounts, transactions)
        return True, "User registered successfully."

    def authenticate_user(self, username: str, password: str) -> Optional[User]:
        users, _, _ = self.storage.load_data()
        for user in users:
            if user.username == username:
                if user.password_hash == self.hash_password(password, user.salt):
                    return user
        return None
