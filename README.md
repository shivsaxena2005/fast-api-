# Student Management System

A modern Student Management System built using FastAPI, PostgreSQL, JWT Authentication, and dynamic Jinja2 templates.

---

# Features

- User Registration
- User Login with JWT Authentication
- Secure Cookie-Based Authentication
- Add Student Data
- View Student Records
- Update Student Data
- Delete Student Data
- Dynamic UI using HTML + CSS + Jinja2
- Protected Routes using JWT Token Verification

---

# Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend Language |
| FastAPI | Backend Framework |
| PostgreSQL | Database |
| Jinja2Templates | Dynamic HTML Rendering |
| JWT | Authentication |
| HTML/CSS | Frontend UI |
| psycopg2 | PostgreSQL Connection |
| dotenv | Environment Variables |

---

# Project Structure

```text
project/
│
├── main.py
├── from_import_libraries.py
├── .env
│
├── templates/
│   ├── home.html
│   ├── register.html
│   ├── main.html
│   ├── add_student.html
│   ├── update_data.html
│   ├── delete.html
│   └── view_data.html
```

---

# Database Setup

## Database 1 → students

### Table: student

| Column | Type |
|---|---|
| id | INTEGER |
| name | VARCHAR |
| age | INTEGER |

---

## Database 2 → credentials

### Table: credential

| Column | Type |
|---|---|
| email | VARCHAR |
| password | VARCHAR |

---

# Installation

## 1. Clone Repository

```bash
git clone <your_repo_url>
cd project
```

---

## 2. Install Dependencies

```bash
pip install fastapi uvicorn psycopg2 python-dotenv pyjwt jinja2 python-multipart
```

---

## 3. Configure PostgreSQL

Create two PostgreSQL databases:

```text
students
credentials
```

---

## 4. Create Tables

### Student Table

```sql
CREATE TABLE student(
    id INTEGER PRIMARY KEY,
    name VARCHAR(100),
    age INTEGER
);
```

---

### Credential Table

```sql
CREATE TABLE credential(
    email VARCHAR(255),
    password VARCHAR(255)
);
```

---

# Environment Variables

Create `.env` file:

```env
SECRET_KEY=your_secret_key
ALGORITHM=HS256
```

---

# Run Project

```bash
uvicorn main:app --reload
```

---

# Routes

| Route | Method | Purpose |
|---|---|---|
| `/` | GET | Home Page |
| `/register` | GET/POST | Register User |
| `/login` | GET/POST | Login User |
| `/logout` | GET/POST | Logout User |
| `/add` | GET/POST | Add Student |
| `/view_data` | GET | View Students |
| `/update` | GET/POST | Update Student |
| `/delete` | GET/POST | Delete Student |

---

# Authentication Flow

## Login

- User enters email/password
- JWT token generated
- Token stored in HTTP-only cookie

---

## Protected Routes

Routes verify:
- JWT token
- User existence
- Authorization

before allowing access.

---

# Dynamic Frontend

The project uses:
- Glassmorphism UI
- Animated backgrounds
- Dynamic Jinja2 rendering
- Responsive layouts

---

# Example Features

## Add Student

- Prevent duplicate IDs
- Store student data in PostgreSQL

---

## Update Student

- Update name and age using SQL `UPDATE`
- Handles invalid IDs

---

## Delete Student

- Deletes student record by ID
- Handles non-existing IDs

---

# Security Notes

Current implementation includes JWT authentication, but for production improvements:

- Passwords should be hashed using bcrypt
- Avoid storing plain passwords in JWT payload
- Use async PostgreSQL libraries
- Add CSRF protection
- Add proper validation

---

# Future Improvements

- Password Hashing
- Role-Based Authentication
- Pagination
- Search Functionality
- Async Database Support
- REST API Documentation
- Docker Deployment
- WebSocket Support
- Admin Dashboard

---

# Learning Concepts Covered

This project demonstrates:

- FastAPI Routing
- Async Backend Concepts
- Jinja2Templates
- JWT Authentication
- Cookies Handling
- CRUD Operations
- PostgreSQL Integration
- Form Handling
- Dynamic Frontend Development
- Database Transactions

---

# Author

Developed by Shiv Saxena 🚀