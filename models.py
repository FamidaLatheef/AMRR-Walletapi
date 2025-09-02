from typing import Dict, List
from schemas import UserResponse, Transaction

# Dummy users data
users: Dict[int, UserResponse] = {
    1: UserResponse(name="Alice", email="alice@example.com", phone="1111111111", wallet_balance=100.0),
    2: UserResponse(name="Bob", email="bob@example.com", phone="2222222222", wallet_balance=50.0),
}

# Transactions data
transactions: List[Transaction] = []
