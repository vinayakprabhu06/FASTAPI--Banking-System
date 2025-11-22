
#  Simple Banking System API  
A lightweight, modular **FastAPI-based Banking Backend** supporting User Registration, Account Management, Deposits, Withdrawals, Transfers, and Balance Inquiry — all built using **FastAPI + SQLAlchemy + SQLite**.

---

##  Features

-  **User Management** — Create new users with validation  
-  **Account Management** — Create bank accounts per user  
-  **Deposit & Withdraw** — Update balances with transaction logs  
-  **Transfer** — Transfer money between accounts securely  
-  **Balance Inquiry** — Check current balance of any account  
-  **SQLite + SQLAlchemy ORM** — Simple and scalable backend  
-  **FastAPI Auto Docs** — Swagger & Redoc included  

---


##  Installation & Setup

### 1️ Clone the Repository
```bash
git clone <your-repo-url>
cd fastapi-banking-system
```

### 2️ Create Environment (optional)
```bash
python -m venv venv
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows
```

### 3️ Install Dependencies
```bash
pip install -r requirements.txt
```

Or manually:
```
fastapi
uvicorn
sqlalchemy
pydantic
```

### 4️ Run the Server
```bash
uvicorn app.main:app --reload
```

### 5️ Open API Documentation

Swagger UI  
 http://127.0.0.1:8000/docs

Redoc UI  
 http://127.0.0.1:8000/redoc

---

##  API Endpoints

###  **User APIs**
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/users/` | Create a new user |

---

###  **Account APIs**
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/accounts/` | Create a bank account |

---

###  **Transaction APIs**
| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/deposit/{account_number}` | Deposit an amount |
| POST | `/withdraw/{account_number}` | Withdraw an amount |
| POST | `/transfer/` | Transfer funds between accounts |
| GET | `/balance/{account_number}` | Check account balance |

---

##  Database Models (SQLAlchemy)

###  User  
Fields:
- id  
- name  
- email  
- password  
- accounts relationship  

---

###  Account  
Fields:
- id  
- user_id  
- account_number  
- balance  
- transactions  

---

###  Transaction  
Fields:
- id  
- account_id  
- type (deposit / withdrawal / transfer)  
- amount  
- timestamp  
- description  

---

##  Testing

Run:
```bash
python tests/test.py
```

---

##  How It Works (Quick Summary)

###  Database Layer  
Uses:
- SQLAlchemy ORM  
- SQLite engine  
- `SessionLocal()` dependency  

---

###  API Core  
Defined in `main.py`  

Handles:
- Create users  
- Create accounts  
- Deposit / Withdraw  
- Transfer logic  
- Balance check  

---

###  Schemas  
Request/Response validation with Pydantic.

---

##  Future Improvements

✔ Add JWT Authentication  
✔ Add Transaction History Endpoint  
✔ Pagination & Filters  
✔ Admin Dashboard  
✔ Docker Deployment  

---
