import os
import tempfile
import pytest

from banking_app.models import User, Account, Transaction
from banking_app.storage import JSONStorage
from banking_app.auth import AuthService
from banking_app.bank import BankService

@pytest.fixture
def temp_storage():
    fd, path = tempfile.mkstemp(suffix=".json")
    os.close(fd)
    storage = JSONStorage(filepath=path)
    yield storage
    if os.path.exists(path):
        os.remove(path)

def test_user_registration_and_auth(temp_storage):
    auth_service = AuthService(temp_storage)
    
    # Register new user
    success, msg = auth_service.register_user("alice", "securepassword123")
    assert success is True
    
    # Duplicate registration should fail
    success, msg = auth_service.register_user("alice", "anotherpassword")
    assert success is False
    
    # Authenticate valid user
    user = auth_service.authenticate_user("alice", "securepassword123")
    assert user is not None
    assert user.username == "alice"
    
    # Authenticate invalid password
    invalid_user = auth_service.authenticate_user("alice", "wrongpassword")
    assert invalid_user is None

def test_account_operations(temp_storage):
    auth_service = AuthService(temp_storage)
    bank_service = BankService(temp_storage)
    
    auth_service.register_user("bob", "password123")
    
    # Create checking account
    success, msg, acc1 = bank_service.create_account("bob", "Checking")
    assert success is True
    assert acc1 is not None
    assert acc1.balance == 0.0
    
    # Create savings account
    success, msg, acc2 = bank_service.create_account("bob", "Savings")
    assert success is True
    assert acc2 is not None
    
    # Deposit funds
    success, msg = bank_service.deposit(acc1.account_number, 500.00)
    assert success is True
    
    account_checked = bank_service.get_account(acc1.account_number)
    assert account_checked.balance == 500.00
    
    # Withdraw funds
    success, msg = bank_service.withdraw(acc1.account_number, 200.00)
    assert success is True
    
    account_checked = bank_service.get_account(acc1.account_number)
    assert account_checked.balance == 300.00
    
    # Transfer funds between accounts
    success, msg = bank_service.transfer(acc1.account_number, acc2.account_number, 100.00)
    assert success is True
    
    acc1_updated = bank_service.get_account(acc1.account_number)
    acc2_updated = bank_service.get_account(acc2.account_number)
    assert acc1_updated.balance == 200.00
    assert acc2_updated.balance == 100.00
    
    # Transaction history check
    history = bank_service.get_transaction_history(acc1.account_number)
    assert len(history) == 3  # Deposit, Withdrawal, Transfer
