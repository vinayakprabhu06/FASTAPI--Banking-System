from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from uuid import uuid4

from database import Base, engine, get_db
from models import User, Account, Transaction, TransactionType
from schema import UserCreate, AccountCreate, TransactionBase, TransactionResponse, AccountResponse, UserResponse

# Create tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Simple Banking API", version="1.0")


# -----------------------------
# User Management
# -----------------------------
@app.post("/users/", response_model=UserResponse)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        name=user.name,
        email=user.email,
        password=user.password  # Note: Hash passwords in production
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


# -----------------------------
# Account Management
# -----------------------------
@app.post("/accounts/", response_model=AccountResponse)
def create_account(account: AccountCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == account.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    new_account = Account(
        user_id=account.user_id,
        account_number=account.account_number,
        balance=0.0
    )
    db.add(new_account)
    db.commit()
    db.refresh(new_account)
    return new_account


# -----------------------------
# Deposit
# -----------------------------
@app.post("/deposit/{account_number}", response_model=TransactionResponse)
def deposit(account_number: str, transaction: TransactionBase, db: Session = Depends(get_db)):
    account = db.query(Account).filter(Account.account_number == account_number).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    account.balance += transaction.amount
    new_txn = Transaction(
        account_id=account.id,
        type=TransactionType.DEPOSIT,
        amount=transaction.amount,
        description=transaction.description
    )
    db.add(new_txn)
    db.commit()
    db.refresh(new_txn)
    return new_txn


# -----------------------------
# Withdraw
# -----------------------------
@app.post("/withdraw/{account_number}", response_model=TransactionResponse)
def withdraw(account_number: str, transaction: TransactionBase, db: Session = Depends(get_db)):
    account = db.query(Account).filter(Account.account_number == account_number).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    if account.balance < transaction.amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    account.balance -= transaction.amount
    new_txn = Transaction(
        account_id=account.id,
        type=TransactionType.WITHDRAWAL,
        amount=transaction.amount,
        description=transaction.description
    )
    db.add(new_txn)
    db.commit()
    db.refresh(new_txn)
    return new_txn


# -----------------------------
# Transfer
# -----------------------------
@app.post("/transfer/")
def transfer(from_account: str, to_account: str, amount: float, db: Session = Depends(get_db)):
    sender = db.query(Account).filter(Account.account_number == from_account).first()
    receiver = db.query(Account).filter(Account.account_number == to_account).first()

    if not sender or not receiver:
        raise HTTPException(status_code=404, detail="One or both accounts not found")

    if sender.balance < amount:
        raise HTTPException(status_code=400, detail="Insufficient funds")

    # Adjust balances
    sender.balance -= amount
    receiver.balance += amount

    # Record transactions
    txn_out = Transaction(account_id=sender.id, type=TransactionType.TRANSFER, amount=amount, description=f"To {to_account}")
    txn_in = Transaction(account_id=receiver.id, type=TransactionType.TRANSFER, amount=amount, description=f"From {from_account}")

    db.add_all([txn_out, txn_in])
    db.commit()

    return {"message": f"Transferred ₹{amount} from {from_account} to {to_account}"}


# -----------------------------
# Get Account Balance
# -----------------------------
@app.get("/balance/{account_number}")
def get_balance(account_number: str, db: Session = Depends(get_db)):
    account = db.query(Account).filter(Account.account_number == account_number).first()
    if not account:
        raise HTTPException(status_code=404, detail="Account not found")

    return {"account_number": account.account_number, "balance": account.balance}
