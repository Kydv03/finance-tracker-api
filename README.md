# Finance Tracker API

A Python-based REST API built with FastAPI for managing personal financial records,
generating summaries, and handling role-based access control.

---

## Tech Stack

| Tool       | Purpose              |
| ---------- | -------------------- |
| FastAPI    | Web framework        |
| SQLAlchemy | ORM / Database layer |
| SQLite     | Local database       |
| Pydantic   | Input validation     |
| Uvicorn    | ASGI server          |

---

## Project Structure

```
finance_system/
├── main.py                        # App entry point
├── database.py                    # DB connection setup
├── models.py                      # Database table definitions
├── schemas.py                     # Request/response validation
├── seed_data.py                   # Sample data loader
├── routers/
│   ├── transactions.py            # Transaction endpoints
│   ├── analytics.py               # Summary & analytics endpoints
│   └── users.py                   # User management endpoints
└── services/
    ├── transaction_service.py     # Transaction business logic
    └── analytics_service.py       # Analytics business logic
```

---

## Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-link>
cd finance_system
```

### 2. Create and activate virtual environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Load sample data

```bash
python seed_data.py
```

### 5. Run the server

```bash
uvicorn main:app --reload
```

### 6. Open API docs

```
http://127.0.0.1:8000/docs
```

---

## Role Based Access

Roles are passed using the `x-user-role` request header.

| Role    | Permissions                                                    |
| ------- | -------------------------------------------------------------- |
| viewer  | View transactions, recent activity, summary                    |
| analyst | Everything viewer can do + category breakdown + monthly totals |
| admin   | Full access — create, update, delete transactions and users    |

### Example

```
x-user-role: admin    → full access
x-user-role: analyst  → view + analytics
x-user-role: viewer   → view only
```

> Note: In a production system, roles would be managed via JWT authentication.
> For this assignment, roles are passed as a header to keep the focus on
> backend logic and design.

---

## API Endpoints

### Transactions

| Method | Endpoint           | Role Required | Description            |
| ------ | ------------------ | ------------- | ---------------------- |
| GET    | /transactions/     | viewer+       | List all transactions  |
| POST   | /transactions/     | admin         | Create a transaction   |
| GET    | /transactions/{id} | viewer+       | Get single transaction |
| PUT    | /transactions/{id} | admin         | Update a transaction   |
| DELETE | /transactions/{id} | admin         | Delete a transaction   |

### Filters (query parameters on GET /transactions/)

| Parameter | Type    | Example | Description                 |
| --------- | ------- | ------- | --------------------------- |
| type      | string  | expense | Filter by income or expense |
| category  | string  | food    | Filter by category name     |
| month     | integer | 3       | Filter by month number 1-12 |
| year      | integer | 2024    | Filter by year              |

### Analytics

| Method | Endpoint               | Role Required | Description                       |
| ------ | ---------------------- | ------------- | --------------------------------- |
| GET    | /analytics/summary     | viewer+       | Total income, expenses, balance   |
| GET    | /analytics/by-category | analyst+      | Breakdown per category            |
| GET    | /analytics/monthly     | analyst+      | Monthly income and expense totals |
| GET    | /analytics/recent      | viewer+       | Most recent transactions          |

### Users

| Method | Endpoint    | Role Required | Description     |
| ------ | ----------- | ------------- | --------------- |
| POST   | /users/     | admin         | Create a user   |
| GET    | /users/     | admin         | List all users  |
| GET    | /users/{id} | admin         | Get single user |
| DELETE | /users/{id} | admin         | Delete a user   |

---

## Sample Requests

### Create a transaction

```bash
curl -X POST http://127.0.0.1:8000/transactions/ \
  -H "x-user-role: admin" \
  -H "Content-Type: application/json" \
  -d '{
    "amount": 5000,
    "type": "income",
    "category": "freelance",
    "date": "2024-04-01",
    "notes": "Web project payment",
    "user_id": 1
  }'
```

### Get summary

```bash
curl http://127.0.0.1:8000/analytics/summary \
  -H "x-user-role: analyst"
```

### Filter by category

```bash
curl "http://127.0.0.1:8000/transactions/?category=food" \
  -H "x-user-role: viewer"
```

---

## Assumptions Made

- Role is passed as `x-user-role` header for simplicity.
  In production this would use JWT token authentication.
- SQLite is used as the database since this is an assessment project.
  In production PostgreSQL would be preferred.
- One admin user owns all seed transactions.
  In production each user would manage their own records.
- No password system is implemented since the focus is on
  backend structure, business logic, and API design.

---

## Seed Data

Run `python seed_data.py` to load 20 sample transactions across
January to March 2024 with categories like salary, rent, food,
freelance, transport, subscriptions, shopping, health, and education.

Three users are created:

| Username     | Email               | Role    |
| ------------ | ------------------- | ------- |
| admin_user   | admin@finance.com   | admin   |
| analyst_user | analyst@finance.com | analyst |
| viewer_user  | viewer@finance.com  | viewer  |
