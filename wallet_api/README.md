\# Wallet API (FastAPI Assignment)



This project is a simple Wallet Management API built using FastAPI.  

It demonstrates API documentation in Swagger and basic wallet operations.



---



\## 📌 Features



1\. \*\*List Users API\*\* – Fetch all users details (name, email, phone) along with wallet balance.  

&nbsp;  - `GET /users`



2\. \*\*Update Wallet API\*\* – Add or update an amount in a user's wallet.  

&nbsp;  - `PUT /users/{user\_id}/wallet`



3\. \*\*Fetch Transactions API\*\* – Fetch all wallet transactions for a specific user.  

&nbsp;  - `GET /transactions/{user\_id}`



---



\## 🚀 How to Run



1\. \*\*Create virtual environment\*\*

&nbsp;  ```bash

&nbsp;  python -m venv .venv

&nbsp;  .\\.venv\\Scripts\\activate   # On Windows



