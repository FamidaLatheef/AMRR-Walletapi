from fastapi import FastAPI, HTTPException
from schemas import UserResponse, WalletUpdateRequest, Transaction
from models import users, transactions

app = FastAPI(title="Wallet API", description="User wallet management APIs", version="1.0")


# 1) List Users API
@app.get("/users", response_model=list[UserResponse])
def list_users():
    return list(users.values())


# 2) Update Wallet API
@app.put("/users/{user_id}/wallet")
def update_wallet(user_id: int, request: WalletUpdateRequest):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    user = users[user_id]
    user.wallet_balance += request.amount

    # Add a transaction record
    txn_type = "credit" if request.amount >= 0 else "debit"
    transactions.append(Transaction(user_id=user_id, amount=request.amount, type=txn_type))

    return {"message": "Wallet updated successfully", "wallet_balance": user.wallet_balance}


# 3) Fetch Transactions API
@app.get("/transactions/{user_id}", response_model=list[Transaction])
def fetch_transactions(user_id: int):
    if user_id not in users:
        raise HTTPException(status_code=404, detail="User not found")

    user_txns = [txn for txn in transactions if txn.user_id == user_id]
    return user_txns

