import hashlib
import uuid
from datetime import datetime
from typing import Optional
from models import TransactionType, TransactionCreate, TransactionResponse, AccountResponse

class Account:
    def __init__(self, owner_name: str, password_hash: str):
        self.id = str(uuid.uuid4())
        self.owner_name = owner_name
        self.password_hash = password_hash
        self.balance = 0.0
        self.transactions: list[TransactionResponse] = []

    def to_response(self) -> AccountResponse:
        return AccountResponse(
            id=self.id,
            owner_name=self.owner_name,
            balance=self.balance,
            transactions=self.transactions,
        )

    def check_password(self, password: str) -> bool:
        return self.password_hash == hash_password(password)

accounts: dict[str, Account] = {}


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode("utf-8")).hexdigest()


def get_account_by_owner(owner_name: str) -> Optional[Account]:
    for account in accounts.values():
        if account.owner_name == owner_name:
            return account
    return None


def get_account_by_id(account_id: str) -> Optional[Account]:
    return accounts.get(account_id)


def create_account(owner_name: str, password: str) -> AccountResponse:
    password_hash = hash_password(password)
    account = Account(owner_name=owner_name, password_hash=password_hash)
    accounts[account.id] = account
    return account.to_response()


def authenticate_user(owner_name: str, password: str) -> Optional[Account]:
    account = get_account_by_owner(owner_name)
    if account and account.check_password(password):
        return account
    return None


def create_transaction(account: Account, payload: TransactionCreate) -> TransactionResponse:
    if payload.type == TransactionType.withdraw and payload.amount > account.balance:
        raise ValueError("Saldo insuficiente para saque")

    if payload.type == TransactionType.deposit:
        account.balance += payload.amount
    else:
        account.balance -= payload.amount

    transaction = TransactionResponse(
        id=str(uuid.uuid4()),
        type=payload.type,
        amount=payload.amount,
        description=payload.description,
        timestamp=datetime.utcnow(),
    )
    account.transactions.append(transaction)
    return transaction


def get_statement(account: Account) -> list[TransactionResponse]:
    return account.transactions
