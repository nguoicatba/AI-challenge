# 📘 Bài 4: Models vs Schemas — Ranh giới giữa Database và API

## Mục lục
1. [Vấn đề: Tại sao cần cả Model lẫn Schema?](#1-vấn-đề-tại-sao-cần-cả-model-lẫn-schema)
2. [ORM Model (SQLAlchemy)](#2-orm-model-sqlalchemy)
3. [Pydantic Schema](#3-pydantic-schema)
4. [So sánh chi tiết](#4-so-sánh-chi-tiết)
5. [Pattern: Multiple Schemas cho 1 Model](#5-pattern-multiple-schemas-cho-1-model)
6. [Data Flow: Request → Schema → Model → Schema → Response](#6-data-flow)
7. [Liên hệ code trong project](#7-liên-hệ-code-trong-project)

---

## 1. Vấn đề: Tại sao cần cả Model lẫn Schema?

### Nếu chỉ dùng 1 class?

```python
# ❌ Dùng 1 class cho cả DB và API
class Task:
    id: int             # Client KHÔNG nên gửi id khi tạo task
    title: str
    password_hash: str  # Client KHÔNG nên thấy field này!
    created_at: datetime # Client KHÔNG nên set field này
```

**Vấn đề**:
- **Create**: Client gửi `id`? Gửi `created_at`? → Không nên!
- **Response**: Client thấy `password_hash`? → Lộ thông tin nhạy cảm!
- **Update**: Client phải gửi TẤT CẢ fields? → Phiền hà!

### Giải pháp: Tách Model và Schema

```
Model (SQLAlchemy) = Đại diện cho TABLE trong database
Schema (Pydantic) = Đại diện cho DATA trong API request/response
```

- **Model**: Định nghĩa cấu trúc bảng DB — tất cả fields, kể cả nhạy cảm
- **Schema**: Định nghĩa data API — chỉ fields mà client cần thấy/gửi

---

## 2. ORM Model (SQLAlchemy)

### Model = Bảng Database

```python
from sqlalchemy import Column, Integer, String, Boolean, DateTime
from sqlalchemy.sql import func
from app.database import Base

class Task(Base):
    __tablename__ = "tasks"  # Tên bảng trong DB
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, nullable=True)
    completed = Column(Boolean, default=False)
    priority = Column(String, default="medium")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
```

### Giải thích từng element

#### `__tablename__`
```python
__tablename__ = "tasks"  # → CREATE TABLE tasks (...)
```
SQLAlchemy dùng tên này để tạo/tìm bảng trong database. Convention: **số nhiều, lowercase**.

#### Column Types

| SQLAlchemy Type | Python Type | SQL Type |
|----------------|-------------|----------|
| `Integer` | `int` | `INTEGER` |
| `String` | `str` | `VARCHAR` |
| `Boolean` | `bool` | `BOOLEAN` |
| `DateTime` | `datetime` | `TIMESTAMP` |
| `Float` | `float` | `FLOAT` |
| `Text` | `str` | `TEXT` (dài hơn VARCHAR) |

#### Column Parameters

| Param | Ý nghĩa | Ví dụ |
|-------|---------|-------|
| `primary_key=True` | Khóa chính, auto-increment | `id` |
| `index=True` | Tạo index → query nhanh hơn | `id`, `title` |
| `nullable=False` | NOT NULL — bắt buộc có giá trị | `title` |
| `nullable=True` | Cho phép NULL | `description` |
| `default=value` | Giá trị mặc định (Python-side) | `completed=False` |
| `server_default=func.now()` | Giá trị mặc định (DB-side) | `created_at` |
| `onupdate=func.now()` | Tự cập nhật khi UPDATE | `updated_at` |

#### `default` vs `server_default`

```python
# default — Python xử lý, DB không biết
completed = Column(Boolean, default=False)
# Python: task.completed = False, rồi INSERT INTO tasks (completed) VALUES (False)

# server_default — Database xử lý
created_at = Column(DateTime, server_default=func.now())
# SQL: CREATE TABLE tasks (created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP)
# Python không cần set, DB tự tạo giá trị
```

**Khi nào dùng `server_default`?**
- Timestamps (`created_at`, `updated_at`)
- Database-specific functions (UUID, sequences)
- Khi data có thể insert trực tiếp vào DB (không qua Python)

---

## 3. Pydantic Schema

### Schema = Hình dạng Data cho API

```python
from pydantic import BaseModel, Field
from datetime import datetime

class TaskCreate(BaseModel):
    """Schema cho CREATE request — Client gửi lên."""
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = None
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")

class TaskResponse(BaseModel):
    """Schema cho Response — Server trả về."""
    id: int
    title: str
    description: str | None
    completed: bool
    priority: str
    created_at: datetime
    
    model_config = {"from_attributes": True}
```

### Pydantic Field Validation

```python
from pydantic import Field

title: str = Field(
    ...,                    # Required (không có default)
    min_length=1,           # Tối thiểu 1 ký tự
    max_length=200,         # Tối đa 200 ký tự
    description="Tiêu đề",  # Hiển thị trong Swagger
    examples=["Học FastAPI"], # Ví dụ trong Swagger
)

priority: str = Field(
    default="medium",                    # Có default
    pattern="^(low|medium|high)$",       # Regex validation
)
```

### `model_config = {"from_attributes": True}`

```python
class TaskResponse(BaseModel):
    model_config = {"from_attributes": True}
```

**Tại sao cần?** Khi trả về response, FastAPI cần convert SQLAlchemy object → Pydantic object:

```python
# SQLAlchemy object truy cập qua attributes
task = db.query(Task).first()
task.title  # "Học FastAPI" — dùng .attribute

# Pydantic mặc định chỉ parse từ dict
TaskResponse(**{"title": "Học FastAPI"})  # ✅ Dict
TaskResponse(title="Học FastAPI")         # ✅ Keyword args

# Với from_attributes=True → cũng parse được từ object
TaskResponse.model_validate(task)  # ✅ SQLAlchemy object
```

Nếu thiếu `from_attributes=True` → `ValidationError` khi trả response!

---

## 4. So sánh chi tiết

| Đặc điểm | Model (SQLAlchemy) | Schema (Pydantic) |
|-----------|-------------------|-------------------|
| **Mục đích** | Map với bảng DB | Validate API data |
| **Kế thừa** | `Base` (DeclarativeBase) | `BaseModel` |
| **Fields** | `Column(Type, ...)` | `field: type = Field(...)` |
| **Validation** | DB-level constraints | Python-level validation |
| **Relationships** | Foreign keys, joins | Không có |
| **Lazy loading** | ✅ Load khi truy cập | ❌ Phải load trước |
| **Serialization** | Không tự serialize | Tự động serialize JSON |

---

## 5. Pattern: Multiple Schemas cho 1 Model

### Tại sao cần nhiều schemas?

```
POST /tasks (Tạo mới)
  → Cần: title, description, priority
  → KHÔNG cần: id, created_at, completed (server tự tạo)

PUT /tasks/{id} (Cập nhật)
  → TẤT CẢ fields đều optional (partial update)
  → KHÔNG cần: id, created_at (không đổi)

GET /tasks/{id} (Response)
  → Trả về TẤT CẢ fields kể cả id, timestamps
```

### Schema Hierarchy

```python
# 1. CREATE — Fields client gửi khi tạo mới
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1)  # Bắt buộc
    description: str | None = None          # Optional
    priority: str = "medium"

# 2. UPDATE — Tất cả optional (partial update)
class TaskUpdate(BaseModel):
    title: str | None = None       # Optional
    description: str | None = None  # Optional
    completed: bool | None = None   # Optional
    priority: str | None = None     # Optional

# 3. RESPONSE — Tất cả fields từ DB
class TaskResponse(BaseModel):
    id: int                    # Server generate
    title: str
    description: str | None
    completed: bool
    priority: str
    created_at: datetime       # Server generate
    updated_at: datetime | None
    
    model_config = {"from_attributes": True}
```

### Pattern nâng cao: Schema Inheritance

```python
# Base schema — common fields
class TaskBase(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = None
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")

# Create — kế thừa base
class TaskCreate(TaskBase):
    pass  # Giống TaskBase

# Update — tất cả optional
class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    completed: bool | None = None
    priority: str | None = None

# Response — thêm fields từ DB
class TaskResponse(TaskBase):
    id: int
    completed: bool
    created_at: datetime
    updated_at: datetime | None
    
    model_config = {"from_attributes": True}
```

---

## 6. Data Flow

```
Client POST /tasks {"title": "Learn", "priority": "high"}
    ↓ FastAPI parse JSON body
    ↓
TaskCreate(title="Learn", priority="high")    ← Pydantic validate
    ↓ .model_dump() → {"title": "Learn", "priority": "high"}
    ↓
Task(**data)                                   ← Tạo SQLAlchemy object
    ↓ db.add(task) → db.commit()
    ↓
Database: INSERT INTO tasks (title, priority) VALUES ("Learn", "high")
    ↓ db.refresh(task) → load id, created_at
    ↓
Task(id=1, title="Learn", ..., created_at=...)  ← SQLAlchemy object
    ↓ response_model=TaskResponse
    ↓
TaskResponse.model_validate(task)              ← Pydantic serialize
    ↓ .model_dump() → JSON
    ↓
Response: {"id": 1, "title": "Learn", "priority": "high", "created_at": "..."}
```

### Các method quan trọng

| Method | Input | Output | Dùng khi |
|--------|-------|--------|----------|
| `schema.model_dump()` | Pydantic obj | `dict` | Trước khi tạo Model |
| `Model(**dict)` | `dict` | SQLAlchemy obj | Tạo record mới |
| `schema.model_dump(exclude_unset=True)` | Pydantic obj | `dict` (chỉ fields có set) | Partial update |
| `TaskResponse.model_validate(obj)` | SQLAlchemy obj | Pydantic obj | Tạo response |

---

## 7. Liên hệ code trong project

### File: `app/models/task.py`

```python
class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False, index=True)
    description = Column(String, nullable=True)
    completed = Column(Boolean, default=False)
    priority = Column(String, default="medium")
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
```

### File: `app/schemas/task.py`

```python
class TaskCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=200)
    description: str | None = None
    priority: str = Field(default="medium", pattern="^(low|medium|high)$")

class TaskUpdate(BaseModel):
    title: str | None = Field(None, min_length=1, max_length=200)
    description: str | None = None
    completed: bool | None = None
    priority: str | None = Field(None, pattern="^(low|medium|high)$")

class TaskResponse(BaseModel):
    id: int
    title: str
    description: str | None
    completed: bool
    priority: str
    created_at: datetime
    updated_at: datetime | None
    model_config = {"from_attributes": True}

class TaskListResponse(BaseModel):
    total: int
    tasks: list[TaskResponse]
```

### Mối quan hệ

```
TaskCreate (input)          Task (DB)           TaskResponse (output)
├── title ─────────────→ ├── title ─────────→ ├── title
├── description ───────→ ├── description ───→ ├── description
├── priority ──────────→ ├── priority ──────→ ├── priority
                         ├── id ────────────→ ├── id
                         ├── completed ────→ ├── completed
                         ├── created_at ───→ ├── created_at
                         └── updated_at ───→ └── updated_at
```

---

## 📝 Bài tập tự luyện

1. **Thêm field**: Thêm `due_date: datetime | None` vào cả Model và các Schemas
2. **Thêm validation**: Thêm validator kiểm tra `due_date` phải >= hiện tại
3. **Exclude field**: Tạo `TaskSummaryResponse` chỉ có `id`, `title`, `completed`

---

> **Tiếp theo**: [Bài 5 - Service Layer Architecture](05-service-layer-architecture.md)
