from pydantic import BaseModel
from typing import List, Optional

# User Schema
class UserBase(BaseModel):
    name: str
    email: str
    phone: str

class UserResponse(UserBase):
    wallet_balance: float

# Wallet Update Schema
class WalletUpdateRequest(BaseModel):
    amount: float

# Transaction Schema
class Transaction(BaseModel):
    user_id: int
    amount: float
    type: str   # "credit" or "debit"
