# 📘 Bài 3: SQLAlchemy & Database

## Mục lục
1. [ORM là gì?](#1-orm-là-gì)
2. [Kiến trúc SQLAlchemy](#2-kiến-trúc-sqlalchemy)
3. [Engine — Kết nối Database](#3-engine--kết-nối-database)
4. [Session — Quản lý Transaction](#4-session--quản-lý-transaction)
5. [Declarative Base — Khai báo Model](#5-declarative-base--khai-báo-model)
6. [Session Lifecycle & get_db()](#6-session-lifecycle--get_db)
7. [Liên hệ code trong project](#7-liên-hệ-code-trong-project)

---

## 1. ORM là gì?

**ORM (Object-Relational Mapping)** là kỹ thuật ánh xạ giữa **objects trong code** và **tables trong database**.

### Không có ORM — Viết SQL thuần

```python
# ❌ Raw SQL — khó maintain, dễ SQL injection
import sqlite3

conn = sqlite3.connect("tasks.db")
cursor = conn.cursor()

# Tạo task
cursor.execute("""
    INSERT INTO tasks (title, description, completed)
    VALUES (?, ?, ?)
""", ("Học Python", "Học OOP", False))

# Lấy tasks
cursor.execute("SELECT * FROM tasks WHERE completed = ?", (False,))
tasks = cursor.fetchall()  # List of tuples → khó dùng
# [(1, "Học Python", "Học OOP", False, "2024-01-01")]
```

### Có ORM — Làm việc với Objects

```python
# ✅ SQLAlchemy ORM — Pythonic, type-safe
from app.models.task import Task

# Tạo task
task = Task(title="Học Python", description="Học OOP", completed=False)
db.add(task)
db.commit()

# Lấy tasks
tasks = db.query(Task).filter(Task.completed == False).all()
# [Task(id=1, title="Học Python", ...), Task(id=2, ...)]
# → Python objects với attributes
```

### So sánh

| | Raw SQL | ORM (SQLAlchemy) |
|-|---------|-----------------|
| Code style | SQL strings | Python objects |
| Type safety | ❌ | ✅ |
| SQL Injection | ⚠️ Dễ mắc | ✅ Tự xử lý |
| Database portability | ❌ SQL khác nhau | ✅ Đổi DB dễ |
| Performance tuning | ✅ Toàn quyền | ⚠️ Cần biết ORM |
| Learning curve | SQL | SQL + ORM |

---

## 2. Kiến trúc SQLAlchemy

SQLAlchemy có **2 layer**:

```
┌─────────────────────────────────────┐
│          ORM Layer (High-level)     │  ← Bạn làm việc ở đây
│  Models, Session, Query API         │
├─────────────────────────────────────┤
│        Core Layer (Low-level)       │  ← ORM dùng ngầm
│  Engine, SQL Expression, Schema     │
├─────────────────────────────────────┤
│           DBAPI Layer               │  ← Driver cụ thể
│  sqlite3, psycopg2, pymysql        │
├─────────────────────────────────────┤
│           Database                  │
│  SQLite, PostgreSQL, MySQL          │
└─────────────────────────────────────┘
```

- **ORM Layer**: Bạn code Python objects, SQLAlchemy tự generate SQL
- **Core Layer**: SQL expression language (dùng khi cần viết query phức tạp mà ORM không cover)
- **DBAPI Layer**: Driver kết nối thực tế đến database cụ thể

---

## 3. Engine — Kết nối Database

### Engine là gì?

**Engine** là **entry point** để kết nối đến database. Nó quản lý:
- **Connection Pool**: Pool các database connections để tái sử dụng
- **Dialect**: Cách generate SQL cho từng loại DB (SQLite, PostgreSQL, MySQL)

```python
from sqlalchemy import create_engine

# SQLite (file-based)
engine = create_engine("sqlite:///./tasks.db")

# PostgreSQL
engine = create_engine("postgresql://user:pass@localhost:5432/mydb")

# MySQL
engine = create_engine("mysql+pymysql://user:pass@localhost:3306/mydb")
```

### Database URL Format

```
dialect+driver://username:password@host:port/database

Ví dụ:
postgresql://admin:secret@db.server.com:5432/production_db
│            │     │      │              │    │
dialect    user  pass   host           port  database
```

### Connection Pool

```
Engine
  ├── Connection Pool
  │     ├── Connection 1 (đang dùng bởi Request A)
  │     ├── Connection 2 (đang dùng bởi Request B)
  │     ├── Connection 3 (rảnh - sẵn sàng dùng)
  │     └── Connection 4 (rảnh - sẵn sàng dùng)
  └── Dialect (SQLite / PostgreSQL / MySQL)
```

**Tại sao cần Pool?**
- Tạo database connection rất **tốn thời gian** (TCP handshake, authentication)
- Pool **tái sử dụng** connections đã tạo → nhanh hơn
- Giới hạn **số connections tối đa** → không quá tải DB

### Đặc biệt với SQLite

```python
engine = create_engine(
    "sqlite:///./tasks.db",
    connect_args={"check_same_thread": False},  # ← Quan trọng!
)
```

**`check_same_thread=False`** — SQLite mặc định chỉ cho phép 1 thread dùng 1 connection. FastAPI dùng multiple threads → cần tắt check này.

> ⚠️ **Chỉ cần cho SQLite**. PostgreSQL/MySQL tự hỗ trợ multi-thread.

---

## 4. Session — Quản lý Transaction

### Session là gì?

**Session** là **workspace** để bạn làm việc với database:

```
Session = "Workspace" tạm thời
  ├── Identity Map (cache objects đã load)
  ├── New objects (chưa commit)
  ├── Modified objects (đã thay đổi)
  ├── Deleted objects (đã đánh dấu xóa)
  └── Transaction (pending)
```

### Session Lifecycle

```python
# 1. Tạo session
session = SessionLocal()

# 2. Thực hiện operations
task = Task(title="New Task")
session.add(task)        # Thêm vào session (chưa lưu DB)

# 3. Commit — Lưu tất cả thay đổi vào DB
session.commit()         # INSERT INTO tasks VALUES (...)

# 4. Refresh — Load lại data mới nhất
session.refresh(task)    # task.id giờ có giá trị (auto-generated)

# 5. Close — Trả connection về pool
session.close()
```

### SessionLocal Factory

```python
from sqlalchemy.orm import sessionmaker

SessionLocal = sessionmaker(
    autocommit=False,   # Phải gọi commit() thủ công
    autoflush=False,    # Không tự flush trước query
    bind=engine,        # Gắn với engine (connection pool)
)
```

**`sessionmaker()`** trả về một **factory** — một class mà mỗi lần gọi `SessionLocal()` sẽ tạo ra session mới.

### Các tham số quan trọng

| Param | Value | Ý nghĩa |
|-------|-------|---------|
| `autocommit` | `False` | Bạn phải gọi `.commit()` để lưu (an toàn hơn) |
| `autoflush` | `False` | Không tự sync xuống DB trước mỗi query (performance) |
| `bind` | `engine` | Session dùng engine nào để kết nối DB |

### Transaction Safety

```python
# ✅ Pattern an toàn
try:
    task = Task(title="New")
    session.add(task)
    session.commit()       # Lưu thành công
except Exception:
    session.rollback()     # ❌ Có lỗi → rollback TẤT CẢ thay đổi
finally:
    session.close()        # Luôn đóng session
```

Nếu không `commit()`, mọi thay đổi sẽ **mất** khi session close — đây là tính chất **ACID** của database.

---

## 5. Declarative Base — Khai báo Model

### Base class

```python
from sqlalchemy.orm import DeclarativeBase

class Base(DeclarativeBase):
    pass
```

**`Base`** là class cha mà TẤT CẢ model phải kế thừa. Nó:
- Giữ **metadata registry** — biết tất cả tables đã khai báo
- Cung cấp **`__tablename__`** convention
- Cho phép `Base.metadata.create_all()` tạo tất cả tables cùng lúc

### Tạo tables

```python
# Tạo TẤT CẢ tables đã khai báo bởi các model kế thừa Base
Base.metadata.create_all(bind=engine)
```

Tương đương SQL:
```sql
CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title VARCHAR NOT NULL,
    description VARCHAR,
    completed BOOLEAN DEFAULT FALSE,
    priority VARCHAR DEFAULT 'medium',
    created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME
);
```

---

## 6. Session Lifecycle & get_db()

### Dependency Injection Pattern

```python
def get_db():
    """Generator function — tạo và cleanup session."""
    db = SessionLocal()
    try:
        yield db       # ← Trả session cho route handler
    finally:
        db.close()     # ← LUÔN đóng session sau khi xử lý xong
```

### Tại sao dùng `yield` thay vì `return`?

```python
# ❌ RETURN — Không cleanup được
def get_db():
    db = SessionLocal()
    return db  # Ai sẽ close session? Quên là leak!

# ✅ YIELD — Tự động cleanup
def get_db():
    db = SessionLocal()
    try:
        yield db       # Trả db cho caller
    finally:
        db.close()     # Chạy SAU KHI route handler xong
```

### Flow chi tiết

```
Request đến route handler
    ↓
FastAPI gọi get_db():
    1. SessionLocal() → tạo session mới
    2. yield db → trả session cho handler
    ↓
Route handler chạy:
    service = TaskService(db)
    task = service.create_task(...)
    ↓
Route handler return response
    ↓
FastAPI tiếp tục get_db():
    3. finally: db.close() → đóng session, trả connection về pool
    ↓
Response gửi về client
```

### Kết hợp với FastAPI Depends()

```python
from fastapi import Depends

@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    #                        ↑ FastAPI tự gọi get_db()
    #                          và inject kết quả vào db
    service = TaskService(db)
    return service.get_tasks()
```

---

## 7. Liên hệ code trong project

### File: `app/database.py`

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import get_settings

settings = get_settings()

# 1. Engine — connection pool + dialect
engine = create_engine(
    settings.DATABASE_URL,                    # Từ config
    connect_args={"check_same_thread": False}, # SQLite only
)

# 2. Session Factory — tạo sessions
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# 3. Base class — cha của tất cả models
class Base(DeclarativeBase):
    pass

# 4. Dependency — inject session vào routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```

### Mối liên hệ giữa các thành phần

```
config.py
  └── DATABASE_URL ─────────────────────┐
                                         ↓
database.py                          create_engine(URL)
  ├── engine ←───────────────────────────┘
  ├── SessionLocal = sessionmaker(bind=engine)
  ├── Base (DeclarativeBase)
  └── get_db() → yield SessionLocal()

models/task.py
  └── class Task(Base)  ←── Kế thừa Base
        ├── __tablename__ = "tasks"
        └── columns: id, title, ...

main.py (lifespan)
  └── Base.metadata.create_all(bind=engine)
        ↑ Đọc tất cả models kế thừa Base
        ↑ Tạo SQL CREATE TABLE
        ↑ Thực thi trên engine

routers/tasks.py
  └── def get_tasks(db = Depends(get_db)):
        ↑ FastAPI inject session
        ↑ Route handler dùng session
        ↑ Sau khi xong → session.close()
```

---

## 📝 Bài tập tự luyện

1. **Xem SQL thực tế**: Thêm `echo=True` vào `create_engine()` để in SQL ra terminal
2. **Thử transaction**: Tạo task, commit, rồi query lại — verify data đã lưu
3. **Thử rollback**: Tạo task nhưng KHÔNG commit, close session → verify data không lưu

---

> **Tiếp theo**: [Bài 4 - Models vs Schemas](04-models-vs-schemas.md)
