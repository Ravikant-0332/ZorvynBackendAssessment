# Finance Data Processing & Access Control API

A RESTful backend service built with Django and Django REST Framework (DRF) to manage financial records, provide dashboard analytics, and enforce strict Role-Based Access Control (RBAC). 

This project was developed as an internship backend assessment, focusing on clean architecture, API design, data aggregation, and security.

---

## 🚀 Tech Stack

* **Language:** Python 3.x
* **Framework:** Django 5.x
* **API Interface:** Django REST Framework (DRF)
* **Authentication:** JSON Web Tokens (JWT) via `djangorestframework-simplejwt`
* **Database:** SQLite (Chosen for simplified evaluator setup)
* **Filtering:** `django-filter`

---

## 🛠️ Features Implemented

1. **Role-Based Access Control (RBAC):** Custom User model supporting three distinct roles: `ADMIN`, `ANALYST`, and `VIEWER`. Custom permission classes restrict endpoint access based on these roles.
2. **JWT Authentication:** Secure, stateless API authentication.
3. **Financial Records Management:** Full CRUD operations for financial transactions with Decimal precision to prevent floating-point errors.
4. **Dashboard Analytics:** Database-level aggregations (using Django ORM's `Sum` and `Count`) to calculate total income, total expenses, net balance, and category-wise breakdowns efficiently.
5. **Data Validation:** Strict input validation ensuring transaction amounts cannot be negative or zero.
6. **Advanced API Features:** Includes pagination, search (by category/notes), and filtering (by transaction type).

---

## ⚙️ Local Setup & Installation

Follow these steps to run the application locally.

**1. Clone the repository and navigate into it:**
```bash
git clone <your-repo-link>
cd <your-repo-folder>
```

**2. Create and activate a virtual environment:**
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

**3. Install dependencies:**
```bash
pip install django djangorestframework djangorestframework-simplejwt django-filter
```

**4. Run database migrations:**
```bash
python manage.py migrate
```

**5. Create an Admin Superuser:**
```bash
python manage.py createsuperuser
```
*(Note: After creating the superuser, log into the Django Admin panel at `http://127.0.0.1:8000/admin/` and ensure the user's "Custom Role" field is set to **Admin** to utilize the API fully).*

**6. Start the development server:**
```bash
python manage.py runserver
```

---

## 📚 API Documentation

All API endpoints are prefixed with `http://127.0.0.1:8000/api/v1/`.
*Note: All protected endpoints require an `Authorization` header formatted as: `Bearer <your_access_token>`*

### 1. Authentication
Endpoints to obtain and refresh JWT tokens. No authentication required to access these.

#### `POST /auth/login/`
* **Description:** Obtain JWT Access & Refresh Tokens.
* **Request Body:**
  ```json
  {
      "username": "admin",
      "password": "yourpassword"
  }
  ```
* **Response (200 OK):**
  ```json
  {
      "refresh": "eyJhbGciOiJIUzI...",
      "access": "eyJhbGciOiJIUzI..."
  }
  ```

#### `POST /auth/refresh/`
* **Description:** Obtain a new access token using a valid refresh token.
* **Request Body:**
  ```json
  {
      "refresh": "eyJhbGciOiJIUzI..."
  }
  ```
* **Response (200 OK):**
  ```json
  {
      "access": "eyJhbGciOiJIUzI..."
  }
  ```

---

### 2. Dashboard Analytics
* **Permissions:** Admin, Analyst, Viewer

#### `GET /dashboard/summary/`
* **Description:** Returns aggregated totals and recent activity.
* **Response (200 OK):**
  ```json
  {
      "total_income": 5000.00,
      "total_expenses": 150.00,
      "net_balance": 4850.00,
      "expense_by_category": [
          {
              "category": "Software",
              "total": 150.00
          }
      ],
      "recent_activity": [
          {
              "id": 1,
              "amount": 150.00,
              "transaction_type": "EXPENSE",
              "category": "Software",
              "date": "2023-10-25"
          }
      ]
  }
  ```

---

### 3. Financial Transactions
* **Permissions:** Admins have full CRUD. Analysts have Read-Only (GET) access. Viewers are forbidden.

#### `GET /transactions/`
* **Description:** List all transactions. Supports pagination, filtering, and searching.
* **Query Parameters:** `?transaction_type=EXPENSE`, `?search=lunch`, `?page=2`
* **Response (200 OK):**
  ```json
  {
      "count": 1,
      "next": null,
      "previous": null,
      "results": [
          {
              "id": 1,
              "user": "admin - Admin",
              "amount": "150.00",
              "transaction_type": "EXPENSE",
              "category": "Software",
              "date": "2023-10-25",
              "notes": "Monthly server costs"
          }
      ]
  }
  ```

#### `POST /transactions/`
* **Description:** Create a new transaction. (Admin only)
* **Request Body:**
  ```json
  {
      "amount": "150.00",
      "transaction_type": "EXPENSE",
      "category": "Software",
      "date": "2023-10-25",
      "notes": "Monthly server costs"
  }
  ```
* **Response (201 Created):** Returns the created transaction object.

#### `GET /transactions/{id}/`
* **Description:** Retrieve details of a specific transaction.
* **Response (200 OK):** Returns the single transaction object.

#### `PUT /transactions/{id}/`
* **Description:** Fully update a specific transaction. (Admin only)
* **Request Body:** Requires all fields (amount, transaction_type, category, date).
* **Response (200 OK):** Returns the updated transaction object.

#### `DELETE /transactions/{id}/`
* **Description:** Delete a specific transaction. (Admin only)
* **Response (204 No Content):** Empty response body.

---

### 4. User Management
* **Permissions:** Admin only.

#### `GET /users/`
* **Description:** List all users in the system.
* **Response (200 OK):**
  ```json
  {
      "count": 2,
      "next": null,
      "previous": null,
      "results": [
          {
              "id": 1,
              "username": "admin",
              "role": "ADMIN",
              "is_active": true
          },
          {
              "id": 2,
              "username": "test_viewer",
              "role": "VIEWER",
              "is_active": true
          }
      ]
  }
  ```

#### `POST /users/`
* **Description:** Create a new user and assign a role.
* **Request Body:**
  ```json
  {
      "username": "new_analyst",
      "password": "securepassword123",
      "role": "ANALYST"
  }
  ```
* **Response (201 Created):** Returns the created user object (password is stripped from the response).

---

## 🧠 Assumptions & Tradeoffs

To strictly meet the assessment criteria while prioritizing maintainability and clean design, the following architectural decisions were made:

1. **Database Selection (SQLite vs. PostgreSQL):**
   * *Assumption:* The primary goal is to evaluate code structure and logic, not DevOps capability.
   * *Tradeoff:* SQLite was chosen to provide a frictionless, zero-setup experience for the evaluator. In a production environment, PostgreSQL would be strictly enforced to handle high concurrency and advanced financial data types.
2. **Authentication Method:**
   * *Assumption:* While the instructions allowed for "mock authentication," demonstrating a real, secure authentication flow is more indicative of production-ready backend engineering.
   * *Tradeoff:* Implemented standard JWT auth. This added slightly more initial configuration but results in a significantly more secure and realistic REST API.
3. **Dashboard Aggregation Logic:**
   * *Assumption:* Financial datasets can grow infinitely large.
   * *Tradeoff:* Dashboard math (totals, net balance) is strictly handled at the database level using Django ORM aggregations (`Sum`, `Count`) rather than iterating through records in Python memory. This ensures the endpoint remains performant even with millions of records.
4. **Superuser Role Initialization:**
   * *Assumption:* Django's default `createsuperuser` CLI bypasses custom fields.
   * *Tradeoff:* Instead of over-engineering a custom CLI command for the assessment, the system relies on the Admin UI to toggle the initial superuser's role to `ADMIN` before interacting with the core API.