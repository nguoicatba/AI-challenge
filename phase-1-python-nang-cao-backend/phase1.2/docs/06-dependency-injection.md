# 📘 Bài 6: Dependency Injection trong FastAPI

## Mục lục
1. [Dependency Injection là gì?](#1-dependency-injection-là-gì)
2. [FastAPI Depends() System](#2-fastapi-depends-system)
3. [Các loại Dependencies](#3-các-loại-dependencies)
4. [Dependency Chain](#4-dependency-chain)
5. [Sub-dependencies và Caching](#5-sub-dependencies-và-caching)
6. [Yield Dependencies — Cleanup Pattern](#6-yield-dependencies--cleanup-pattern)
7. [Liên hệ code trong project](#7-liên-hệ-code-trong-project)

---

## 1. Dependency Injection là gì?

### Khái niệm

**Dependency Injection (DI)** = "Đưa từ bên ngoài vào" thay vì "tự tạo bên trong".

```python
# ❌ Tight Coupling — Function TỰ tạo dependency
def get_tasks():
    db = SessionLocal()      # Tự tạo → khó thay đổi, khó test
    tasks = db.query(Task).all()
    db.close()
    return tasks

# ✅ Dependency Injection — Nhận dependency từ bên ngoài
def get_tasks(db: Session):  # Ai đó INJECT db vào → linh hoạt
    tasks = db.query(Task).all()
    return tasks
```

### Ví dụ đời thực

```
Tight Coupling (tự mua nguyên liệu):
    Đầu bếp → Chợ → Mua rau → Nấu ăn
    (Đầu bếp phải biết đi chợ, phải biết chợ nào, giá cả...)

Dependency Injection (được giao nguyên liệu):
    Nhà cung cấp → Giao rau → Đầu bếp → Nấu ăn
    (Đầu bếp chỉ cần biết nấu, không quan tâm rau từ đâu)
```

### 3 lợi ích chính

| Lợi ích | Giải thích |
|---------|------------|
| **Testability** | Test: inject mock DB. Production: inject real DB |
| **Flexibility** | Đổi PostgreSQL → MySQL? Chỉ đổi cách tạo dependency |
| **Separation** | Function không biết dependency tạo ra sao → clean code |

---

## 2. FastAPI Depends() System

### Cú pháp cơ bản

```python
from fastapi import Depends

# 1. Định nghĩa dependency function
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 2. Inject vào route handler bằng Depends()
@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    #                       ↑ FastAPI tự gọi get_db()
    #                         và truyền kết quả vào `db`
    service = TaskService(db)
    return service.get_tasks()
```

### Lifecycle của Depends()

```
Request đến
    ↓
FastAPI thấy: db = Depends(get_db)
    ↓
FastAPI gọi: get_db()
    ↓
get_db() yield db → FastAPI nhận db
    ↓
FastAPI gọi: get_tasks(db=<yielded_db>)
    ↓
get_tasks() chạy xong, return response
    ↓
FastAPI quay lại get_db(), chạy finally: db.close()
    ↓
Response gửi về client
```

### Type Annotations + Depends = Auto Documentation

```python
@router.get("/tasks")
def get_tasks(
    db: Session = Depends(get_db),           # Ẩn khỏi Swagger
    skip: int = Query(default=0, ge=0),      # Hiện trong Swagger
    limit: int = Query(default=10, ge=1),    # Hiện trong Swagger
):
    ...
```

Dependencies qua `Depends()` **KHÔNG hiện trong Swagger UI** — vì chúng là internal dependencies, không phải API parameters.

---

## 3. Các loại Dependencies

### 3.1 Function Dependencies

```python
# Hàm thường
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Sử dụng
@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    ...
```

### 3.2 Class Dependencies

```python
class Pagination:
    def __init__(
        self,
        skip: int = Query(default=0, ge=0),
        limit: int = Query(default=10, ge=1, le=100),
    ):
        self.skip = skip
        self.limit = limit

# Sử dụng — Depends gọi class() như function
@router.get("/tasks")
def get_tasks(pagination: Pagination = Depends()):
    # pagination.skip, pagination.limit
    ...
```

**`Depends()`** không có argument = `Depends(Pagination)` — FastAPI tự suy ra class từ type annotation.

### 3.3 Callable Dependencies

```python
class DatabaseChecker:
    def __init__(self, min_connections: int):
        self.min_connections = min_connections
    
    def __call__(self):
        """Callable — instance đóng vai trò function."""
        # Check database health
        return True

# Tạo instance với config
check_db = DatabaseChecker(min_connections=5)

# Dùng instance như dependency
@router.get("/health")
def health(db_ok: bool = Depends(check_db)):
    return {"db": db_ok}
```

---

## 4. Dependency Chain

### Dependencies có thể depend lẫn nhau

```python
# Level 0: Config
def get_settings():
    return Settings()

# Level 1: Database (depends on settings)
def get_db(settings = Depends(get_settings)):
    engine = create_engine(settings.DATABASE_URL)
    db = sessionmaker(bind=engine)()
    try:
        yield db
    finally:
        db.close()

# Level 2: Service (depends on db)
def get_task_service(db: Session = Depends(get_db)):
    return TaskService(db)

# Level 3: Route handler
@router.get("/tasks")
def get_tasks(service: TaskService = Depends(get_task_service)):
    return service.get_tasks()
```

### Dependency Tree

```
get_tasks (route handler)
  └── get_task_service
        └── get_db
              └── get_settings

FastAPI resolve từ LÁ lên GỐC:
1. get_settings() → Settings
2. get_db(settings) → Session
3. get_task_service(db) → TaskService
4. get_tasks(service) → Response
```

---

## 5. Sub-dependencies và Caching

### Cùng dependency dùng nhiều lần

```python
@router.get("/tasks")
def get_tasks(
    db: Session = Depends(get_db),       # get_db lần 1
    service: TaskService = Depends(get_task_service),  # get_db lần 2?
):
    ...
```

**FastAPI tự động cache**: `get_db()` chỉ gọi **1 lần** trong cùng 1 request. Cả `db` và `service` dùng chung cùng 1 session.

### Tắt caching (nếu cần)

```python
@router.get("/tasks")
def get_tasks(
    db1: Session = Depends(get_db),                     # Session 1
    db2: Session = Depends(get_db, use_cache=False),     # Session 2 khác!
):
    ...
```

---

## 6. Yield Dependencies — Cleanup Pattern

### `yield` vs `return`

```python
# RETURN — Không cleanup
def get_db():
    return SessionLocal()  # ← Ai đóng session?

# YIELD — Tự động cleanup
def get_db():
    db = SessionLocal()    # Setup
    try:
        yield db           # ← Trả cho route handler
    finally:
        db.close()         # ← Cleanup SAU KHI handler xong
```

### Flow chi tiết

```
              get_db()                    route_handler(db)
              ┌──────┐                    ┌──────────────┐
              │Setup │ db = SessionLocal()│              │
              │      │                    │              │
              │yield ├─── db ───────────→ │ Dùng db      │
              │      │                    │              │
              │      │                    │ return resp  │
              │      │ ←──────────────── │              │
              │Clean │ db.close()         └──────────────┘
              └──────┘
```

### Exception Handling trong Yield Dependencies

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    except Exception:
        db.rollback()   # Rollback nếu có lỗi
        raise           # Re-raise exception
    finally:
        db.close()      # Luôn close session
```

---

## 7. Liên hệ code trong project

### File: `app/dependencies.py`

```python
from app.database import get_db  # Re-export từ database.py

# Tập trung dependencies ở 1 nơi
# Dễ tìm, dễ quản lý, dễ thay đổi
```

### File: `app/database.py` (get_db)

```python
def get_db():
    """Dependency: Cung cấp database session cho mỗi request."""
    db = SessionLocal()
    try:
        yield db       # Inject vào route handler
    finally:
        db.close()     # Cleanup sau khi xong
```

### File: `app/routers/tasks.py` (sử dụng)

```python
from app.dependencies import get_db

@router.get("/tasks")
def get_tasks(
    db: Session = Depends(get_db),              # DI: Session
    skip: int = Query(default=0, ge=0),         # Query param
    limit: int = Query(default=10, ge=1, le=100),
    completed: bool | None = Query(default=None),
):
    service = TaskService(db)                    # Constructor DI
    return service.get_tasks(skip, limit, completed)
```

### 2 kiểu DI trong project

```
Kiểu 1: FastAPI Depends() (Framework-level)
    Route handler ← Depends(get_db) ← db: Session

Kiểu 2: Constructor Injection (Application-level)
    TaskService(db) ← db: Session từ Depends
```

### Full Dependency Chain

```
Client Request
    ↓
FastAPI resolve dependencies:
  ┌── get_db() → tạo Session, yield
  ↓
Router: create_task(task_data, db)
  ┌── TaskService(db) → constructor injection
  ↓
Service: create_task(task_data)
  ├── db.add(task) → dùng injected session
  ├── db.commit()
  └── return task
  ↓
Response sent
  ↓
FastAPI cleanup:
  └── get_db() finally → db.close()
```

---

## 📝 Bài tập tự luyện

1. **Class dependency**: Tạo `Pagination` class dependency (skip, limit) thay vì khai báo trực tiếp trong route
2. **Chaining**: Tạo dependency `get_task_service(db = Depends(get_db))` trả về `TaskService`
3. **Auth dependency**: Tạo `get_current_user()` dependency giả — kiểm tra header `X-API-Key`

---

> **Tiếp theo**: [Bài 7 - Middleware](07-middleware.md)
