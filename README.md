# 🚀 TaskFlow Hub — Full-Stack Task & Project Management Platform

A modern, production-grade web application built with **FastAPI**, **React (Vite)**, **Tailwind CSS**, and **SQLAlchemy**. Features JWT authentication, role-based access control, task management workflows, image avatar processing, transactional email logs, and automated testing suites.

---

## 🛠 Tech Stack

- **Frontend:** React 19, Vite, Tailwind CSS, Lucide React, Axios, React Router v6, Zustand.
- **Backend:** FastAPI, Python 3.11+, SQLAlchemy ORM, SQLite / PostgreSQL, Pydantic v2, Loguru.
- **Security:** Bcrypt password hashing, JWT Access & Refresh tokens, CORS protection.
- **Testing:** Pytest, HTTPX TestClient.

---

## ⚡ Quick Start

### 1. Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # Linux/Mac

pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000