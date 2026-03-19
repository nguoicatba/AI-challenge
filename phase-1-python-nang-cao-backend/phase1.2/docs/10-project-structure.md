# 📘 Bài 10: Project Structure — Tổng quan kiến trúc

## Mục lục
1. [Cấu trúc thư mục](#1-cấu-trúc-thư-mục)
2. [Mỗi file làm gì?](#2-mỗi-file-làm-gì)
3. [Flow xử lý Request](#3-flow-xử-lý-request)
4. [Dependency Graph](#4-dependency-graph)
5. [Convention & Best Practices](#5-convention--best-practices)
6. [Mở rộng project](#6-mở-rộng-project)

---

## 1. Cấu trúc thư mục

```
phase1.2/
├── app/                     # Source code chính
│   ├── __init__.py          # Đánh dấu Python package
│   ├── main.py              # Entry point — khởi tạo FastAPI app
│   ├── config.py            # Settings từ .env (Pydantic)
│   ├── database.py          # SQLAlchemy engine, session, Base
│   ├── dependencies.py      # FastAPI dependencies (get_db)
│   ├── middleware.py         # Custom middleware (logging)
│   ├── models/              # SQLAlchemy ORM models
│   │   ├── __init__.py
│   │   └── task.py          # Task table definition
│   ├── schemas/             # Pydantic schemas (request/response)
│   │   ├── __init__.py
│   │   └── task.py          # TaskCreate, TaskUpdate, TaskResponse
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   └── task_service.py  # TaskService CRUD operations
│   └── routers/             # API endpoints
│       ├── __init__.py
│       └── tasks.py         # Task CRUD routes
├── tests/                   # Test files
│   ├── __init__.py
│   ├── conftest.py          # Shared fixtures (db, client)
│   └── test_tasks.py        # Task API tests
├── docs/                    # Tài liệu lý thuyết
├── .env                     # Environment variables
├── requirements.txt         # Python dependencies
└── README.md               # Hướng dẫn sử dụng
```

---

## 2. Mỗi file làm gì?

### `main.py` — Entry Point

```python
# Khởi tạo FastAPI app
# Mount routers
# Đăng ký middleware
# Tạo database tables
# Endpoint "/" (health check)
```

**Vai trò**: "Nhạc trưởng" — nối tất cả components lại với nhau.

### `config.py` — Configuration

```python
# Load settings từ .env
# DATABASE_URL, APP_NAME, DEBUG, API_V1_PREFIX
# Pydantic Settings: validate, type conversion
```

**Vai trò**: Tách cấu hình khỏi code → dễ thay đổi theo environment.

### `database.py` — Database Connection

```python
# SQLAlchemy Engine (kết nối DB)
# SessionLocal (factory tạo session)
# Base (base class cho models)
# get_db() (yield dependency)
```

**Vai trò**: Quản lý kết nối database, cung cấp session.

### `models/task.py` — ORM Model

```python
# class Task(Base) — maps to "tasks" table
# Columns: id, title, description, completed, priority, created_at, updated_at
```

**Vai trò**: Định nghĩa schema database bằng Python classes.

### `schemas/task.py` — Pydantic Schemas

```python
# TaskBase — shared fields
# TaskCreate — input khi tạo (extends TaskBase)
# TaskUpdate — input khi update (optional fields)
# TaskResponse — output format (includes id, timestamps)
# TaskListResponse — paginated list
```

**Vai trò**: Validate input, format output, tạo API docs.

### `services/task_service.py` — Business Logic

```python
# class TaskService — CRUD operations
# create_task, get_tasks, get_task, update_task, delete_task
# HTTP exceptions khi lỗi (404, etc.)
```

**Vai trò**: Chứa logic nghiệp vụ, tách khỏi HTTP concerns.

### `routers/tasks.py` — API Endpoints

```python
# APIRouter(prefix="/tasks", tags=["Tasks"])
# POST /    → create_task
# GET /     → get_tasks
# GET /{id} → get_task
# PUT /{id} → update_task
# DEL /{id} → delete_task
```

**Vai trò**: Định nghĩa URL mapping, delegate cho Service.

### `middleware.py` — Cross-cutting Concerns

```python
# LoggingMiddleware — log request/response
# X-Process-Time header
```

**Vai trò**: Xử lý chung cho tất cả requests.

---

## 3. Flow xử lý Request

### POST /api/v1/tasks — Tạo task mới

```
1. Client gửi HTTP POST /api/v1/tasks
   Body: {"title": "Learn FastAPI"}

2. [Middleware] LoggingMiddleware
   → Log: "📨 POST /api/v1/tasks"
   → ghi start_time

3. [FastAPI Router] Match route: tasks.router → create_task()

4. [Pydantic] Validate body → TaskCreate
   → OK: {"title": "Learn FastAPI", "description": None, ...}
   → FAIL: 422 Validation Error

5. [Dependency] Depends(get_db)
   → Tạo Session, yield cho handler

6. [Router] create_task(task_data, db)
   → TaskService(db).create_task(task_data)

7. [Service] create_task():
   → Task(**data.model_dump())     ← Tạo ORM object
   → db.add(task)                  ← Mark for INSERT
   → db.commit()                   ← Execute SQL
   → db.refresh(task)              ← Load id, created_at

8. [FastAPI] Serialize task → TaskResponse (Pydantic)
   → Filter fields theo response_model

9. [Dependency Cleanup] get_db() finally
   → db.close()

10. [Middleware] LoggingMiddleware
    → Tính process_time
    → Thêm X-Process-Time header
    → Log: "📬 POST /api/v1/tasks - 201 - 0.0234s"

11. Response 201 Created
    {"id": 1, "title": "Learn FastAPI", ...}
```

---

## 4. Dependency Graph

```
main.py
  ├── config.py (Settings)
  ├── database.py (Engine, Session, Base)
  │     └── config.py (DATABASE_URL)
  ├── middleware.py (LoggingMiddleware)
  ├── dependencies.py
  │     └── database.py (get_db)
  └── routers/tasks.py
        ├── schemas/task.py (TaskCreate, TaskResponse)
        ├── services/task_service.py
        │     └── models/task.py (Task ORM)
        └── dependencies.py (get_db)
```

### Import Rules

```
✅ Allowed (top-down):
main → routers → services → models
main → config
main → database
main → middleware

❌ Not Allowed (circular):
models → services    (models không import services)
services → routers   (services không import routers)
database → main      (database không import main)
```

---

## 5. Convention & Best Practices

### Naming Conventions

| Item | Convention | Ví dụ |
|------|-----------|-------|
| Folder | lowercase, plural | `models/`, `routers/` |
| File | lowercase, singular | `task.py`, `task_service.py` |
| Class | PascalCase | `TaskService`, `TaskCreate` |
| Function | snake_case | `create_task`, `get_db` |
| Variable | snake_case | `task_data`, `db_session` |
| Constant | UPPER_SNAKE | `DATABASE_URL`, `API_V1_PREFIX` |

### File Organization

1. **Imports** — Standard lib → Third-party → Local
2. **Constants** — Module-level constants
3. **Classes/Functions** — Main code
4. **Bottom** — No loose code

```python
# 1. Standard library
import os
from datetime import datetime

# 2. Third-party
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

# 3. Local
from app.models.task import Task
from app.schemas.task import TaskCreate
```

### Single Responsibility

```
Mỗi file có MỘT nhiệm vụ:
  config.py     → Chỉ quản lý config
  database.py   → Chỉ quản lý DB connection
  task.py       → Chỉ định nghĩa Task model
  task_service  → Chỉ chứa Task business logic
```

---

## 6. Mở rộng project

### Thêm CRUD mới (ví dụ: Users)

```
1. Tạo model:     app/models/user.py       → class User(Base)
2. Tạo schema:    app/schemas/user.py      → UserCreate, UserResponse
3. Tạo service:   app/services/user_service.py → UserService
4. Tạo router:    app/routers/users.py     → APIRouter(prefix="/users")
5. Mount router:  app/main.py              → app.include_router(users.router)
6. Tạo tests:     tests/test_users.py      → TestCreateUser, etc.
```

### Cấu trúc sau khi thêm Users

```
app/
├── models/
│   ├── task.py        # Existing
│   └── user.py        # NEW
├── schemas/
│   ├── task.py        # Existing
│   └── user.py        # NEW
├── services/
│   ├── task_service.py    # Existing
│   └── user_service.py    # NEW
├── routers/
│   ├── tasks.py       # Existing
│   └── users.py       # NEW
```

→ **Mỗi domain (task, user)** có bộ 4 files riêng: model, schema, service, router.

### Thêm Auth, Caching, etc.

```
app/
├── auth/                 # Authentication module
│   ├── jwt.py
│   └── permissions.py
├── utils/                # Utilities
│   ├── cache.py
│   └── email.py
├── middleware.py          # Thêm AuthMiddleware, RateLimitMiddleware
```

---

## 📝 Tổng kết Phase 1.2

### Kiến thức đã học

| # | Chủ đề | File |
|---|--------|------|
| 1 | FastAPI Fundamentals | `01-fastapi-fundamentals.md` |
| 2 | Pydantic & Config | `02-pydantic-config.md` |
| 3 | SQLAlchemy & Database | `03-sqlalchemy-database.md` |
| 4 | Models vs Schemas | `04-models-vs-schemas.md` |
| 5 | Service Layer | `05-service-layer-architecture.md` |
| 6 | Dependency Injection | `06-dependency-injection.md` |
| 7 | Middleware | `07-middleware.md` |
| 8 | CRUD Router | `08-crud-router.md` |
| 9 | Testing with Pytest | `09-testing-pytest.md` |
| 10 | Project Structure | `10-project-structure.md` |

### Kỹ năng đạt được

- ✅ Thiết kế RESTful API với FastAPI
- ✅ Validate data với Pydantic
- ✅ Kết nối database với SQLAlchemy
- ✅ Áp dụng kiến trúc 3 tầng
- ✅ Dependency Injection pattern
- ✅ Middleware pattern
- ✅ Testing API với Pytest
- ✅ Tổ chức project chuyên nghiệp

---

> **Chúc mừng!** Bạn đã hoàn thành Phase 1.2. Hãy đọc code trong `app/` và chạy tests để củng cố kiến thức!
