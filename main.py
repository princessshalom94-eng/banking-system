import os
import sys

# Ensure banking_system directory is in Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from banking_app.storage import JSONStorage
from banking_app.auth import AuthService
from banking_app.bank import BankService
from banking_app.cli import BankingCLI

def main():
    storage = JSONStorage(filepath="data/bank_data.json")
    auth_service = AuthService(storage)
    bank_service = BankService(storage)
    
    cli = BankingCLI(auth_service, bank_service)
    cli.run()

if __name__ == "__main__":
    main()
