# 🎯 FASTAPI PRACTICE CHECKLIST — TỰ CODE TỪ ZERO
> **Mục tiêu**: Tự tay build lại toàn bộ Task Manager API từ đầu, hiểu sâu từng bước.
> **Thời gian ước tính**: 4-6 giờ (chia thành 8 bài tập)
>
> ⚠️ **Quan trọng**: KHÔNG copy-paste từ project có sẵn. Hãy đọc đề bài, suy nghĩ, rồi tự code.
> Nếu bí, hãy đọc lại docs tương ứng trước khi xem code mẫu.

---

## 📋 Cách sử dụng checklist này

```
[ ] = chưa làm
[/] = đang làm  
[x] = đã hoàn thành
```

**Mỗi bài tập gồm:**
1. 🎯 **Mục tiêu** — bạn sẽ học được gì
2. 📝 **Đề bài** — yêu cầu cụ thể cần code
3. ✅ **Verification** — cách kiểm tra kết quả
4. 💡 **Gợi ý** — hints nếu bị stuck (cố gắng tự làm trước)
5. 📖 **Đọc thêm** — doc nào nên đọc lại

---

## 🛠️ Chuẩn bị trước khi bắt đầu

### Tạo workspace mới
```powershell
# Tạo folder mới (KHÔNG dùng folder phase1.2 cũ)
mkdir D:\job\practice\fastapi-task-manager
cd D:\job\practice\fastapi-task-manager

# Tạo virtual environment
python -m venv venv
.\venv\Scripts\activate

# Tạo requirements.txt và install
```

> [!IMPORTANT]
> **Làm trong folder mới hoàn toàn**, không copy gì từ project cũ.
> Coi project cũ `phase1.2/` như "đáp án" chỉ xem khi thực sự cần.

---

## BÀI TẬP 1: Project Setup & Hello World
**⏱️ ~15 phút | 📖 Đọc: `01-fastapi-basics.md`**

### 🎯 Mục tiêu
- Hiểu cách tạo project Python từ đầu
- Cài đặt dependencies
- Chạy FastAPI server đầu tiên

### 📝 Đề bài

- [ ] **1.1** Tạo file `requirements.txt` với các packages cần thiết:
  - `fastapi`, `uvicorn[standard]`, `pydantic`, `pydantic-settings`
  - `sqlalchemy`, `alembic`
  - `pytest`, `httpx`
  - `python-dotenv`

- [ ] **1.2** Install dependencies:
  ```powershell
  pip install -r requirements.txt
  ```

- [ ] **1.3** Tạo cấu trúc folder:
  ```
  fastapi-task-manager/
  ├── app/
  │   ├── __init__.py
  │   ├── main.py
  │   ├── models/
  │   │   └── __init__.py
  │   ├── schemas/
  │   │   └── __init__.py
  │   ├── routers/
  │   │   └── __init__.py
  │   └── services/
  │       └── __init__.py
  ├── tests/
  │   └── __init__.py
  ├── requirements.txt
  └── .env
  ```

- [ ] **1.4** Viết `app/main.py` với:
  - Tạo `FastAPI()` app instance
  - 1 endpoint `GET /` trả về `{"message": "Hello FastAPI!"}`
  - 1 endpoint `GET /health` trả về `{"status": "healthy"}`

- [ ] **1.5** Chạy server và test:
  ```powershell
  uvicorn app.main:app --reload --port 8000
  ```

### ✅ Verification
- [ ] Mở browser `http://localhost:8000/` → thấy JSON message
- [ ] Mở `http://localhost:8000/docs` → thấy Swagger UI
- [ ] Mở `http://localhost:8000/health` → thấy `{"status": "healthy"}`

### 💡 Gợi ý
<details>
<summary>Click nếu bí (cố tự làm trước!)</summary>

```python
from fastapi import FastAPI

app = FastAPI(title="...", version="...")

@app.get("/")
async def root():
    return {"message": "..."}
```
</details>

---

## BÀI TẬP 2: Config & Environment Variables
**⏱️ ~20 phút | 📖 Đọc: `02-pydantic-config.md`**

### 🎯 Mục tiêu
- Sử dụng `pydantic-settings` để quản lý config
- Hiểu `.env` file và environment variables
- Pattern `lru_cache` để cache settings

### 📝 Đề bài

- [ ] **2.1** Tạo file `.env`:
  ```env
  APP_NAME=FastAPI Task Manager
  APP_VERSION=1.0.0
  DEBUG=true
  DATABASE_URL=sqlite:///./tasks.db
  SECRET_KEY=my-secret-key
  ```

- [ ] **2.2** Tạo `app/config.py`:
  - Class `Settings` kế thừa `BaseSettings`
  - Các fields: `APP_NAME`, `APP_VERSION`, `DEBUG`, `DATABASE_URL`, `SECRET_KEY`, `ALLOWED_ORIGINS`
  - Config `model_config` để đọc từ `.env`
  - Function `get_settings()` với `@lru_cache()`

- [ ] **2.3** Cập nhật `app/main.py` — dùng settings cho `title` và `version` của app

- [ ] **2.4** Cập nhật endpoint `GET /` — trả về `APP_NAME` và `APP_VERSION` từ settings

### ✅ Verification
- [ ] `GET /` trả về app name từ `.env`
- [ ] Thay đổi `APP_NAME` trong `.env`, restart server → tên mới hiển thị
- [ ] Thử xóa `DATABASE_URL` khỏi `.env` → app vẫn chạy (dùng default value)

### 💡 Gợi ý
<details>
<summary>Click nếu bí</summary>

```python
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    APP_NAME: str = "Default Name"
    # ...
    model_config = {"env_file": ".env", ...}

@lru_cache()
def get_settings() -> Settings:
    return Settings()
```
</details>

### 🧠 Câu hỏi tự kiểm tra
1. `@lru_cache()` làm gì? Tại sao cần nó?
2. Nếu `.env` có `DEBUG=true` nhưng environment variable `DEBUG=false`, cái nào thắng?
3. `model_config` khác gì so với `class Config`?

---

## BÀI TẬP 3: Database & SQLAlchemy Setup
**⏱️ ~25 phút | 📖 Đọc: `03-sqlalchemy-database.md`**

### 🎯 Mục tiêu
- Hiểu Engine → Session → Base (3 trụ cột của SQLAlchemy)
- Tạo database connection
- Viết `get_db()` dependency

### 📝 Đề bài

- [ ] **3.1** Tạo `app/database.py` với đầy đủ:
  - `engine` — dùng `create_engine()` với URL từ settings
  - `SessionLocal` — dùng `sessionmaker()`
  - `Base` — class kế thừa `DeclarativeBase`
  - `get_db()` — generator function dùng `yield`

- [ ] **3.2** Cập nhật `app/main.py`:
  - Thêm **lifespan** function (asynccontextmanager)
  - Trong startup: gọi `Base.metadata.create_all(bind=engine)`
  - Truyền `lifespan` vào `FastAPI()`

### ✅ Verification
- [ ] Chạy server → thấy log `"Starting up..."` và `"Database tables created!"`
- [ ] File `tasks.db` xuất hiện trong project folder
- [ ] Shutdown server (Ctrl+C) → thấy log `"Shutting down..."`

### 💡 Gợi ý
<details>
<summary>Click nếu bí — Engine</summary>

```python
engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False},  # cho SQLite
)
```
</details>

<details>
<summary>Click nếu bí — get_db()</summary>

```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
```
</details>

<details>
<summary>Click nếu bí — Lifespan</summary>

```python
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # startup
    print("Starting up...")
    Base.metadata.create_all(bind=engine)
    yield  # app đang chạy
    # shutdown
    print("Shutting down...")
```
</details>

### 🧠 Câu hỏi tự kiểm tra
1. `yield` trong `get_db()` khác gì `return`?
2. `check_same_thread=False` dùng cho gì? DB nào cần?
3. `autocommit=False` nghĩa là gì?

---

## BÀI TẬP 4: Task Model (ORM)
**⏱️ ~20 phút | 📖 Đọc: `03-sqlalchemy-database.md`, `04-models-vs-schemas.md`**

### 🎯 Mục tiêu
- Tạo SQLAlchemy ORM model
- Hiểu Column types, constraints, defaults
- Hiểu sự khác biệt Model vs Schema

### 📝 Đề bài

- [ ] **4.1** Tạo `app/models/task.py` — class `Task(Base)`:
  | Column       | Type            | Constraints                        |
  |--------------|-----------------|------------------------------------|
  | `id`         | Integer         | primary_key, index, autoincrement  |
  | `title`      | String(200)     | nullable=False, index=True         |
  | `description`| Text            | nullable=True, default=""          |
  | `completed`  | Boolean         | default=False, nullable=False      |
  | `priority`   | String(10)      | default="medium", nullable=False   |
  | `created_at` | DateTime        | server_default=func.now()          |
  | `updated_at` | DateTime        | server_default=func.now(), onupdate=func.now() |

- [ ] **4.2** Thêm method `__repr__()` cho Task class

- [ ] **4.3** Export model: trong `app/models/__init__.py`, import `Task`

### ✅ Verification
- [ ] Xóa file `tasks.db` cũ (nếu có), restart server
- [ ] File `tasks.db` mới được tạo với schema đúng
- [ ] Mở SQLite viewer (DB Browser for SQLite hoặc VS Code extension) → thấy bảng `tasks` với đúng columns

### 💡 Gợi ý
<details>
<summary>Click nếu bí — imports</summary>

```python
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.sql import func
from app.database import Base
```
</details>

### 🧠 Câu hỏi tự kiểm tra
1. `server_default` vs `default` khác gì?
2. Tại sao `title` cần `index=True`?
3. `onupdate=func.now()` hoạt động khi nào?

---

## BÀI TẬP 5: Pydantic Schemas
**⏱️ ~25 phút | 📖 Đọc: `04-models-vs-schemas.md`**

### 🎯 Mục tiêu
- Tạo Pydantic schemas cho request/response validation
- Hiểu schema inheritance pattern
- Hiểu `model_config = ConfigDict(from_attributes=True)`

### 📝 Đề bài

- [ ] **5.1** Tạo `app/schemas/task.py` với:

  - **PriorityEnum** — Enum class với `LOW`, `MEDIUM`, `HIGH`

  - **TaskBase** — Base schema:
    - `title`: str, required, min_length=1, max_length=200
    - `description`: str | None, default=None, max_length=1000
    - `priority`: PriorityEnum, default=MEDIUM

  - **TaskCreate(TaskBase)** — cho POST request (pass, kế thừa đủ rồi)

  - **TaskUpdate(BaseModel)** — cho PUT request (tất cả fields optional):
    - `title`: str | None
    - `description`: str | None
    - `completed`: bool | None
    - `priority`: PriorityEnum | None

  - **TaskResponse(TaskBase)** — cho response:
    - Thêm: `id`, `completed`, `created_at`, `updated_at`
    - `model_config = ConfigDict(from_attributes=True)`

  - **TaskListResponse(BaseModel)** — cho list response:
    - `total`: int
    - `tasks`: list[TaskResponse]

### ✅ Verification
- [ ] Mở Python shell, test tạo schema instances:
  ```python
  from app.schemas.task import TaskCreate, PriorityEnum
  t = TaskCreate(title="Test")
  print(t.model_dump())
  # Nên ra: {'title': 'Test', 'description': None, 'priority': 'medium'}
  ```
- [ ] Test validation lỗi:
  ```python
  TaskCreate(title="")  # Phải raise ValidationError (min_length=1)
  ```

### 💡 Gợi ý
<details>
<summary>Click nếu bí — Field validation</summary>

```python
from pydantic import BaseModel, Field, ConfigDict

class TaskBase(BaseModel):
    title: str = Field(
        ...,             # required
        min_length=1,
        max_length=200,
    )
```
</details>

### 🧠 Câu hỏi tự kiểm tra
1. Tại sao `TaskUpdate` kế thừa `BaseModel` mà không kế thừa `TaskBase`?
2. `from_attributes=True` giải quyết vấn đề gì?
3. `model_dump(exclude_unset=True)` trả về gì nếu client chỉ gửi `{"title": "X"}`?

---

## BÀI TẬP 6: Service Layer + Router (CRUD)
**⏱️ ~45 phút | 📖 Đọc: `05-crud-service.md`, `06-dependency-injection.md`**

> [!IMPORTANT]
> Đây là bài tập quan trọng nhất! Tập trung hiểu flow: **Router → Service → Database**

### 🎯 Mục tiêu
- Viết business logic trong Service layer
- Viết API endpoints trong Router
- Hiểu Dependency Injection với `Depends()`

### 📝 Đề bài — PHẦN A: Service Layer

- [ ] **6.1** Tạo `app/services/task_service.py` — class `TaskService`:

  ```
  class TaskService:
      def __init__(self, db: Session)
      
      # READ
      def get_tasks(skip, limit, completed) -> list[Task]
      def get_task(task_id) -> Task | None
      def count_tasks(completed) -> int
      
      # CREATE
      def create_task(task_data: TaskCreate) -> Task
      
      # UPDATE
      def update_task(task_id, task_data: TaskUpdate) -> Task | None
      
      # DELETE
      def delete_task(task_id) -> bool
  ```

- [ ] **6.2** Implement từng method, chú ý:
  - `get_tasks`: query chain với filter, order_by, offset, limit
  - `create_task`: model_dump → tạo model → add → commit → refresh
  - `update_task`: dùng `exclude_unset=True` cho partial update
  - `delete_task`: trả `True/False`

### 📝 Đề bài — PHẦN B: Router

- [ ] **6.3** Tạo `app/routers/tasks.py`:

  | Method | Path             | Action  | Status Code | Response Model     |
  |--------|------------------|---------|-------------|--------------------|
  | GET    | `/`              | List    | 200         | TaskListResponse   |
  | GET    | `/{task_id}`     | Get one | 200         | TaskResponse       |
  | POST   | `/`              | Create  | 201         | TaskResponse       |
  | PUT    | `/{task_id}`     | Update  | 200         | TaskResponse       |
  | DELETE | `/{task_id}`     | Delete  | 204         | None               |

- [ ] **6.4** Mỗi endpoint cần:
  - Tạo `TaskService(db)` instance
  - Gọi service method tương ứng
  - Raise `HTTPException(404)` khi không tìm thấy task

- [ ] **6.5** Đăng ký router trong `main.py`:
  ```python
  app.include_router(tasks.router, prefix="/api/v1", tags=["Tasks"])
  ```

### ✅ Verification — Test bằng Swagger UI (`/docs`)

Test theo thứ tự:
- [ ] **POST** `/api/v1/tasks/` — tạo task mới → phải trả 201
- [ ] **GET** `/api/v1/tasks/` — lấy danh sách → phải thấy task vừa tạo
- [ ] **GET** `/api/v1/tasks/1` — lấy chi tiết → phải thấy task
- [ ] **PUT** `/api/v1/tasks/1` — đổi title → phải thấy title mới
- [ ] **DELETE** `/api/v1/tasks/1` — xóa → phải trả 204
- [ ] **GET** `/api/v1/tasks/1` — verify đã xóa → phải trả 404

### 💡 Gợi ý
<details>
<summary>Click nếu bí — Router prefix</summary>

```python
router = APIRouter(prefix="/tasks")

@router.get("/", response_model=TaskListResponse)
def get_tasks(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = TaskService(db)
    # ...
```
</details>

<details>
<summary>Click nếu bí — Partial Update</summary>

```python
# Chỉ lấy fields mà client thực sự gửi
update_data = task_data.model_dump(exclude_unset=True)
for field, value in update_data.items():
    setattr(db_task, field, value)
```
</details>

### 🧠 Câu hỏi tự kiểm tra
1. Tại sao `TaskService` nhận `db` qua `__init__` mà không import global?
2. `exclude_unset=True` khác gì `exclude_none=True`?
3. Tại sao DELETE trả 204 chứ không phải 200?

---

## BÀI TẬP 7: Middleware
**⏱️ ~15 phút | 📖 Đọc: `07-middleware.md`**

### 🎯 Mục tiêu
- Hiểu middleware hoạt động thế nào (trước/sau request)
- Tạo custom middleware
- Đăng ký middleware + CORS

### 📝 Đề bài

- [ ] **7.1** Tạo `app/middleware.py` — class `LoggingMiddleware(BaseHTTPMiddleware)`:
  - Override `dispatch()` method
  - Đo thời gian xử lý request (tính bằng ms)
  - Log format: `✅ GET /api/v1/tasks 200 - 15.23ms`
  - Thêm response header `X-Process-Time`

- [ ] **7.2** Đăng ký middleware trong `main.py`:
  - CORS middleware (CORSMiddleware) với allowed origins từ settings
  - Custom LoggingMiddleware

### ✅ Verification
- [ ] Gọi bất kỳ API endpoint → terminal hiển thị log với thời gian xử lý
- [ ] Check response headers → thấy `X-Process-Time`
- [ ] Gọi endpoint lỗi (GET task không tồn tại) → log hiển thị ❌ với status 404

### 💡 Gợi ý
<details>
<summary>Click nếu bí</summary>

```python
import time
from starlette.middleware.base import BaseHTTPMiddleware

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        start = time.time()
        response = await call_next(request)
        duration = (time.time() - start) * 1000
        # log...
        return response
```
</details>

---

## BÀI TẬP 8: Testing với Pytest
**⏱️ ~35 phút | 📖 Đọc: `08-testing.md`**

### 🎯 Mục tiêu
- Setup test database riêng biệt
- Viết fixtures với `conftest.py`
- Override dependencies cho testing
- Viết tests cho tất cả CRUD endpoints

### 📝 Đề bài — PHẦN A: Test Setup

- [ ] **8.1** Tạo `tests/conftest.py`:
  - Test database riêng (SQLite file hoặc in-memory)
  - Fixture `db_session` — scope="function", create/drop all tables mỗi test
  - Fixture `client` — TestClient với dependency override cho `get_db`

### 📝 Đề bài — PHẦN B: Viết Tests

- [ ] **8.2** Tạo `tests/test_tasks.py` — viết tests cho:

  **Root endpoints:**
  - [ ] `test_root` — GET / trả 200 + message
  - [ ] `test_health` — GET /health trả 200

  **POST (Create):**
  - [ ] `test_create_task_success` — tạo task đầy đủ fields → 201
  - [ ] `test_create_task_minimal` — chỉ gửi title → 201 + default values
  - [ ] `test_create_task_no_title` — thiếu title → 422
  - [ ] `test_create_task_empty_title` — title="" → 422

  **GET (Read):**
  - [ ] `test_get_tasks_empty` — khi chưa có data → total=0
  - [ ] `test_get_tasks_with_data` — tạo 3 tasks, get → total=3
  - [ ] `test_get_tasks_pagination` — test skip/limit
  - [ ] `test_get_task_success` — lấy 1 task theo id → 200
  - [ ] `test_get_task_not_found` — id không tồn tại → 404

  **PUT (Update):**
  - [ ] `test_update_title` — đổi title → 200 + title mới
  - [ ] `test_update_completed` — toggle completed → 200
  - [ ] `test_update_not_found` — id không tồn tại → 404

  **DELETE:**
  - [ ] `test_delete_success` — xóa → 204, get lại → 404
  - [ ] `test_delete_not_found` → 404

### ✅ Verification
```powershell
# Chạy toàn bộ tests
pytest -v

# Chạy test cụ thể
pytest tests/test_tasks.py -v

# Chạy theo keyword
pytest -k "test_create" -v
```
- [ ] **Tất cả tests PASS** (xanh hết)
- [ ] Không có test nào bị skip hay error

### 💡 Gợi ý
<details>
<summary>Click nếu bí — conftest pattern</summary>

```python
@pytest.fixture(scope="function")
def db_session():
    Base.metadata.create_all(bind=test_engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=test_engine)

@pytest.fixture(scope="function")
def client(db_session):
    def override_get_db():
        yield db_session
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
```
</details>

<details>
<summary>Click nếu bí — test pattern</summary>

```python
def test_create_task_success(self, client):
    # Arrange
    data = {"title": "Test Task", "priority": "high"}
    # Act
    response = client.post("/api/v1/tasks/", json=data)
    # Assert
    assert response.status_code == 201
    assert response.json()["title"] == "Test Task"
```
</details>

---

## 🏆 BÀI TẬP BONUS: Tự mở rộng (Nâng cao)

Sau khi hoàn thành 8 bài trên, thử tự thêm:

### Bonus 1: Dependencies nâng cao
- [ ] Tạo `app/dependencies.py` — class `PaginationParams` và `CommonQueryParams`
- [ ] Refactor router dùng class-based dependencies thay vì inline Query params

### Bonus 2: Search & Filter
- [ ] Thêm tính năng search task by title (LIKE query)
- [ ] Thêm filter theo priority

### Bonus 3: Docker
- [ ] Viết `Dockerfile` cho app
- [ ] Viết `docker-compose.yml` (app + Adminer)
- [ ] Build & run bằng Docker

### Bonus 4: Error Handling tập trung
- [ ] Tạo custom exception classes
- [ ] Thêm exception handlers trong `main.py`
- [ ] Trả error response thống nhất format

---

## 📊 Bảng tracking tiến độ

| # | Bài tập               | Status | Thời gian thực tế | Ghi chú |
|---|----------------------|--------|-------------------|---------|
| 1 | Project Setup        | [ ]    |                   |         |
| 2 | Config & .env        | [ ]    |                   |         |
| 3 | Database Setup       | [ ]    |                   |         |
| 4 | Task Model (ORM)     | [ ]    |                   |         |
| 5 | Pydantic Schemas     | [ ]    |                   |         |
| 6 | Service + Router     | [ ]    |                   |         |
| 7 | Middleware           | [ ]    |                   |         |
| 8 | Testing (Pytest)     | [ ]    |                   |         |
| B1| Dependencies nâng cao| [ ]    |                   |         |
| B2| Search & Filter      | [ ]    |                   |         |
| B3| Docker               | [ ]    |                   |         |
| B4| Error Handling       | [ ]    |                   |         |

---

## 🔑 Tips khi practice

1. **Đừng vội** — đọc kỹ đề bài, hiểu trước khi code
2. **Type trước, chạy sau** — tự gõ code, KHÔNG copy-paste
3. **Đọc error messages** — lỗi chính là cách học tốt nhất
4. **Commit thường xuyên** — `git init` ngay từ đầu, commit sau mỗi bài tập
5. **Ghi chú** — viết comment giải thích BẰNG NGÔN NGỮ CỦA BẠN, không copy

> [!TIP]
> **Flow đề xuất khi bị stuck:**
> 1. Đọc lại error message cẩn thận
> 2. Đọc lại doc tương ứng trong folder `docs/`
> 3. Xem phần "💡 Gợi ý" của bài tập
> 4. Google/StackOverflow với error message
> 5. Cuối cùng mới xem code mẫu trong `phase1.2/app/`
