# 📘 Bài 5: Service Layer Architecture — Kiến trúc 3 tầng

## Mục lục
1. [Vấn đề: Fat Controllers](#1-vấn-đề-fat-controllers)
2. [Kiến trúc 3 tầng (3-Layer Architecture)](#2-kiến-trúc-3-tầng)
3. [Service Layer — Tầng Business Logic](#3-service-layer--tầng-business-logic)
4. [Tại sao tách Service ra khỏi Router?](#4-tại-sao-tách-service-ra-khỏi-router)
5. [CRUD Operations trong Service](#5-crud-operations-trong-service)
6. [Error Handling trong Service](#6-error-handling-trong-service)
7. [Liên hệ code trong project](#7-liên-hệ-code-trong-project)

---

## 1. Vấn đề: Fat Controllers

### Mọi thứ dồn vào Router

```python
# ❌ Fat Controller — Router làm quá nhiều việc
@router.post("/tasks")
def create_task(task_data: TaskCreate, db: Session = Depends(get_db)):
    # Validation logic
    if len(task_data.title) > 200:
        raise HTTPException(400, "Title too long")
    
    # Business logic
    existing = db.query(Task).filter(Task.title == task_data.title).first()
    if existing:
        raise HTTPException(409, "Task already exists")
    
    # Database logic
    task = Task(**task_data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    
    # Notification logic
    send_slack_notification(f"New task: {task.title}")
    
    return task
```

**Vấn đề**:
- 🍝 **Spaghetti code**: Validation, business logic, DB, notification lẫn lộn
- 🧪 **Khó test**: Muốn test business logic phải mock cả HTTP, DB, Slack
- 🔄 **Không reusable**: Logic tạo task chỉ dùng được qua HTTP endpoint
- 📏 **Khó maintain**: Thêm feature → Router phình to

---

## 2. Kiến trúc 3 tầng

```
┌──────────────────────────────────────────────┐
│  Presentation Layer (Router/Controller)      │
│  → Nhận request, trả response                │
│  → Validation input (Pydantic)               │
│  → KHÔNG có business logic                   │
├──────────────────────────────────────────────┤
│  Business Layer (Service)                    │
│  → Xử lý logic nghiệp vụ                    │
│  → Quyết định: tạo/sửa/xóa gì              │
│  → Raise exception khi có lỗi nghiệp vụ     │
├──────────────────────────────────────────────┤
│  Data Layer (Repository/Database)            │
│  → Truy vấn database                         │
│  → CRUD operations cơ bản                    │
│  → Không biết về business rules              │
└──────────────────────────────────────────────┘
```

### Nguyên tắc: Mỗi tầng CHỈ nói chuyện với tầng liền kề

```
Router → Service → Database     ✅ Đúng
Router → Database               ❌ SAI — Bỏ qua Service
Service → Router                ❌ SAI — Đi ngược
```

---

## 3. Service Layer — Tầng Business Logic

### Service là gì?

**Service** là class chứa **business logic** — các quy tắc và xử lý nghiệp vụ:

```python
class TaskService:
    def __init__(self, db: Session):
        self.db = db  # Inject database session
    
    def create_task(self, task_data: TaskCreate) -> Task:
        """Business logic: Tạo task mới."""
        task = Task(**task_data.model_dump())
        self.db.add(task)
        self.db.commit()
        self.db.refresh(task)
        return task
    
    def get_tasks(self, skip=0, limit=10, completed=None) -> dict:
        """Business logic: Lấy danh sách tasks với filter."""
        query = self.db.query(Task)
        if completed is not None:
            query = query.filter(Task.completed == completed)
        total = query.count()
        tasks = query.offset(skip).limit(limit).all()
        return {"total": total, "tasks": tasks}
```

### Constructor Injection

```python
class TaskService:
    def __init__(self, db: Session):
        self.db = db  # ← Inject session, không tự tạo
```

**Tại sao inject `db` thay vì tự tạo?**

```python
# ❌ Service tự tạo session — Tight coupling
class TaskService:
    def __init__(self):
        self.db = SessionLocal()  # Service biết cách tạo DB → khó test

# ✅ Inject session — Loose coupling
class TaskService:
    def __init__(self, db: Session):
        self.db = db  # Service không quan tâm session từ đâu → dễ test
```

Khi test: truyền **test DB session** thay vì real DB session.

---

## 4. Tại sao tách Service ra khỏi Router?

### So sánh

```python
# ❌ Logic TRONG Router
@router.post("/tasks")
def create_task(task_data: TaskCreate, db = Depends(get_db)):
    task = Task(**task_data.model_dump())
    db.add(task)
    db.commit()
    db.refresh(task)
    return task

# ✅ Logic TRONG Service
@router.post("/tasks")
def create_task(task_data: TaskCreate, db = Depends(get_db)):
    service = TaskService(db)
    return service.create_task(task_data)  # 1 dòng!
```

### Lợi ích

| Lợi ích | Giải thích |
|---------|------------|
| **Testability** | Test service **không cần** HTTP client |
| **Reusability** | Dùng `TaskService` trong CLI, background job, không chỉ API |
| **Single Responsibility** | Router: HTTP, Service: Business, DB: Data |
| **Readability** | Router method ngắn gọn, dễ đọc flow |
| **Maintainability** | Thay đổi logic → sửa Service, Router không đổi |

### Ví dụ reuse Service

```python
# 1. Dùng trong API Route
@router.post("/tasks")
def create_task(task_data, db = Depends(get_db)):
    service = TaskService(db)
    return service.create_task(task_data)

# 2. Dùng trong CLI script
def import_tasks_from_csv(csv_file):
    db = SessionLocal()
    service = TaskService(db)
    for row in csv.reader(csv_file):
        service.create_task(TaskCreate(title=row[0]))
    db.close()

# 3. Dùng trong background job
def daily_cleanup():
    db = SessionLocal()
    service = TaskService(db)
    service.delete_old_completed_tasks(days=30)
    db.close()
```

→ Logic tạo task **viết 1 lần**, dùng **nhiều nơi**.

---

## 5. CRUD Operations trong Service

### Create

```python
def create_task(self, task_data: TaskCreate) -> Task:
    task = Task(**task_data.model_dump())
    #          ↑ Unpack dict thành keyword arguments
    # task_data.model_dump() = {"title": "...", "description": "..."}
    # Task(title="...", description="...")
    
    self.db.add(task)      # Đánh dấu: sẽ INSERT
    self.db.commit()       # Thực hiện INSERT thật
    self.db.refresh(task)  # Load lại: lấy id, created_at từ DB
    return task
```

### Read (Single)

```python
def get_task(self, task_id: int) -> Task:
    task = self.db.query(Task).filter(Task.id == task_id).first()
    #            ↑ SELECT     ↑ WHERE id = ?       ↑ LIMIT 1
    
    if not task:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id {task_id} not found"
        )
    return task
```

### Read (List with filters)

```python
def get_tasks(self, skip=0, limit=10, completed=None) -> dict:
    query = self.db.query(Task)           # SELECT * FROM tasks
    
    if completed is not None:
        query = query.filter(Task.completed == completed)
        # WHERE completed = True/False
    
    total = query.count()                  # COUNT(*)
    tasks = query.offset(skip).limit(limit).all()
    #             ↑ OFFSET 0    ↑ LIMIT 10  ↑ Execute
    
    return {"total": total, "tasks": tasks}
```

### Update (Partial)

```python
def update_task(self, task_id: int, task_data: TaskUpdate) -> Task:
    task = self.get_task(task_id)  # Reuse get_task (404 if not found)
    
    update_data = task_data.model_dump(exclude_unset=True)
    # exclude_unset=True → chỉ lấy fields client GỬI
    # Client gửi {"title": "New"} → {"title": "New"}
    # KHÔNG bao gồm completed, priority dù chúng có default
    
    for key, value in update_data.items():
        setattr(task, key, value)
        # task.title = "New"
    
    self.db.commit()
    self.db.refresh(task)
    return task
```

**`exclude_unset=True`** — Điểm quan trọng nhất của partial update:
- Client gửi `{"title": "New"}` → chỉ update `title`
- `completed`, `priority` KHÔNG gửi → KHÔNG thay đổi
- Nếu dùng `model_dump()` (không có `exclude_unset`) → fields có default=None sẽ ghi đè giá trị DB

### Delete

```python
def delete_task(self, task_id: int) -> Task:
    task = self.get_task(task_id)  # 404 if not found
    self.db.delete(task)           # DELETE FROM tasks WHERE id = ?
    self.db.commit()
    return task
```

---

## 6. Error Handling trong Service

### HTTPException trong Service

```python
from fastapi import HTTPException

class TaskService:
    def get_task(self, task_id: int) -> Task:
        task = self.db.query(Task).filter(Task.id == task_id).first()
        if not task:
            raise HTTPException(
                status_code=404,
                detail=f"Task with id {task_id} not found"
            )
        return task
```

FastAPI sẽ catch `HTTPException` và tự tạo error response:
```json
{
    "detail": "Task with id 999 not found"
}
```

### Phân loại HTTP Status Codes

| Code | Ý nghĩa | Dùng khi |
|------|---------|----------|
| `200` | OK | Thành công |
| `201` | Created | Tạo mới thành công |
| `204` | No Content | Xóa thành công |
| `400` | Bad Request | Input không hợp lệ |
| `404` | Not Found | Resource không tồn tại |
| `422` | Unprocessable Entity | Validation error (Pydantic) |
| `500` | Internal Server Error | Lỗi server |

---

## 7. Liên hệ code trong project

### File: `app/services/task_service.py`

```python
class TaskService:
    def __init__(self, db: Session):
        self.db = db
    
    def create_task(self, task_data):   # Create
    def get_tasks(self, ...):           # Read (list)
    def get_task(self, task_id):        # Read (single)
    def update_task(self, ...):         # Update
    def delete_task(self, task_id):     # Delete
```

### File: `app/routers/tasks.py` (sử dụng Service)

```python
@router.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task_data: TaskCreate, db: Session = Depends(get_db)):
    service = TaskService(db)                  # Tạo service
    return service.create_task(task_data)       # Delegate cho service
```

### Flow đầy đủ

```
POST /api/v1/tasks {"title": "Learn FastAPI"}
    ↓
[Router] Nhận request, validate body thành TaskCreate
    ↓
[Router] Tạo TaskService(db)
    ↓
[Service] create_task(task_data):
    → Task(**data.model_dump()) → tạo ORM object
    → db.add(task) → thêm vào session
    → db.commit() → lưu DB
    → db.refresh(task) → load id, created_at
    → return task
    ↓
[Router] Trả task → FastAPI serialize qua TaskResponse
    ↓
Response 201: {"id": 1, "title": "Learn FastAPI", ...}
```

---

## 📝 Bài tập tự luyện

1. **Thêm method**: Tạo `toggle_task(task_id)` trong Service — đảo trạng thái `completed`
2. **Thêm filter**: Thêm filter `priority` vào `get_tasks()`
3. **Business rule**: Không cho xóa task chưa completed — raise 400 error

---

> **Tiếp theo**: [Bài 6 - Dependency Injection](06-dependency-injection.md)
