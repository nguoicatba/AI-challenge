# 📘 Bài 8: CRUD Router & RESTful Endpoints

## Mục lục
1. [RESTful API Design](#1-restful-api-design)
2. [APIRouter — Module hóa Routes](#2-apirouter--module-hóa-routes)
3. [CRUD Endpoints Pattern](#3-crud-endpoints-pattern)
4. [Path Parameters và Query Parameters](#4-path-parameters-và-query-parameters)
5. [Response Model và Status Code](#5-response-model-và-status-code)
6. [Versioning API](#6-versioning-api)
7. [Liên hệ code trong project](#7-liên-hệ-code-trong-project)

---

## 1. RESTful API Design

### REST là gì?

**REST (REpresentational State Transfer)** — Kiến trúc API dùng:
- **Resources**: Danh từ (tasks, users) — KHÔNG dùng động từ
- **HTTP Methods**: Hành động (GET, POST, PUT, DELETE)
- **URLs**: Đường dẫn tới resources

### HTTP Methods = CRUD

| Method | CRUD | Ý nghĩa | Ví dụ |
|--------|------|---------|-------|
| `GET` | Read | Lấy data | `GET /tasks` |
| `POST` | Create | Tạo mới | `POST /tasks` |
| `PUT` | Update (full) | Thay thế toàn bộ | `PUT /tasks/1` |
| `PATCH` | Update (partial) | Sửa một phần | `PATCH /tasks/1` |
| `DELETE` | Delete | Xóa | `DELETE /tasks/1` |

### URL Design

```
✅ Tốt:
GET    /api/v1/tasks          # Lấy danh sách tasks
GET    /api/v1/tasks/1        # Lấy task có id=1
POST   /api/v1/tasks          # Tạo task mới
PUT    /api/v1/tasks/1        # Update task id=1
DELETE /api/v1/tasks/1        # Xóa task id=1

❌ Xấu:
GET    /api/v1/getTasks       # Dùng động từ → SAI
POST   /api/v1/createTask     # Dùng động từ → SAI
GET    /api/v1/task            # Dùng số ít → Nên dùng số nhiều
DELETE /api/v1/deleteTask/1   # Dùng động từ → SAI
```

### Nguyên tắc

1. URL dùng **danh từ số nhiều**: `/tasks` không phải `/task`
2. HTTP method thể hiện **hành động**: GET = lấy, POST = tạo
3. **Không có động từ** trong URL
4. Dùng **path parameter** cho ID: `/tasks/1`
5. Dùng **query parameter** cho filter: `/tasks?completed=true`

---

## 2. APIRouter — Module hóa Routes

### Tại sao cần Router?

```python
# ❌ Tất cả routes nằm trong main.py
app = FastAPI()

@app.get("/tasks")        # Task routes
@app.post("/tasks")
@app.get("/users")        # User routes
@app.post("/users")
@app.get("/projects")     # Project routes
# ... 100+ routes → main.py khổng lồ!
```

### Tách routes bằng APIRouter

```python
# app/routers/tasks.py
from fastapi import APIRouter

router = APIRouter(
    prefix="/tasks",        # Tất cả routes bắt đầu bằng /tasks
    tags=["Tasks"],         # Nhóm trong Swagger UI
)

@router.get("/")           # GET /tasks
@router.post("/")          # POST /tasks
@router.get("/{task_id}")  # GET /tasks/1
```

```python
# app/main.py — Mount router
from app.routers import tasks

app.include_router(
    tasks.router,
    prefix="/api/v1",       # Thêm prefix → /api/v1/tasks
)
```

### Kết quả

```
/api/v1/tasks           = prefix "/api/v1" + router prefix "/tasks" + route "/"
/api/v1/tasks/1         = prefix "/api/v1" + router prefix "/tasks" + route "/{task_id}"
```

---

## 3. CRUD Endpoints Pattern

### Create (POST)

```python
@router.post(
    "/",
    response_model=TaskResponse,   # Schema cho response
    status_code=status.HTTP_201_CREATED,  # 201 thay vì 200
    summary="Create a new task",
)
def create_task(
    task_data: TaskCreate,              # Request body (Pydantic)
    db: Session = Depends(get_db),      # DI: database session
):
    service = TaskService(db)
    return service.create_task(task_data)
```

**`status_code=201`**: Convention — tạo resource mới → trả 201 Created.

### Read Many (GET list)

```python
@router.get(
    "/",
    response_model=TaskListResponse,
    summary="Get all tasks",
)
def get_tasks(
    db: Session = Depends(get_db),
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    completed: bool | None = Query(default=None),
):
    service = TaskService(db)
    result = service.get_tasks(skip=skip, limit=limit, completed=completed)
    return result
```

### Read One (GET by ID)

```python
@router.get(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Get task by ID",
)
def get_task(
    task_id: int = Path(..., gt=0),     # Path parameter, phải > 0
    db: Session = Depends(get_db),
):
    service = TaskService(db)
    return service.get_task(task_id)
```

### Update (PUT)

```python
@router.put(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Update a task",
)
def update_task(
    task_id: int = Path(..., gt=0),
    task_data: TaskUpdate = ...,        # Request body  
    db: Session = Depends(get_db),
):
    service = TaskService(db)
    return service.update_task(task_id, task_data)
```

### Delete (DELETE)

```python
@router.delete(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Delete a task",
)
def delete_task(
    task_id: int = Path(..., gt=0),
    db: Session = Depends(get_db),
):
    service = TaskService(db)
    return service.delete_task(task_id)
```

---

## 4. Path Parameters và Query Parameters

### Path Parameters — Xác định resource

```python
@router.get("/{task_id}")
def get_task(
    task_id: int = Path(..., gt=0, description="ID of the task"),
):
    ...
# URL: /tasks/42
# task_id = 42
```

**Path(...)**: `...` = required (bắt buộc).

### Query Parameters — Filter/Pagination

```python
@router.get("/")
def get_tasks(
    skip: int = Query(default=0, ge=0, description="Skip N items"),
    limit: int = Query(default=10, ge=1, le=100, description="Limit"),
    completed: bool | None = Query(default=None, description="Filter"),
):
    ...
# URL: /tasks?skip=0&limit=5&completed=true
```

**Query()**: Tự động thêm vào Swagger docs với validation.

### Phân biệt

```
Path Parameter:   /tasks/42       → Xác định RESOURCE CỤ THỂ (task nào?)
Query Parameter:  /tasks?limit=5  → BỔ SUNG: filter, sort, pagination
```

---

## 5. Response Model và Status Code

### response_model — Control output shape

```python
@router.get("/{task_id}", response_model=TaskResponse)
def get_task(...):
    return task  # FastAPI serialize qua TaskResponse
    # Chỉ trả fields trong TaskResponse
    # Ẩn fields nhạy cảm (password, internal_id...)
```

### Status codes phổ biến

```python
from fastapi import status

@router.post("/", status_code=status.HTTP_201_CREATED)    # Tạo mới
@router.get("/", status_code=status.HTTP_200_OK)           # Mặc định
@router.delete("/{id}", status_code=status.HTTP_200_OK)    # Xóa (trả data)
```

| Code | Constant | Dùng khi |
|------|----------|----------|
| 200 | `HTTP_200_OK` | Thành công (mặc định) |
| 201 | `HTTP_201_CREATED` | Tạo resource mới |
| 204 | `HTTP_204_NO_CONTENT` | Xóa, không trả body |
| 400 | `HTTP_400_BAD_REQUEST` | Input sai |
| 404 | `HTTP_404_NOT_FOUND` | Resource không tồn tại |
| 422 | `HTTP_422_UNPROCESSABLE_ENTITY` | Validation error |

---

## 6. Versioning API

### URL-based Versioning

```python
# app/main.py
app.include_router(tasks.router, prefix="/api/v1")
#                                       ↑ Version 1

# Tương lai: thêm v2
app.include_router(tasks_v2.router, prefix="/api/v2")
```

### Tại sao cần versioning?

```
Không có versioning:
  → Thay đổi response format → Tất cả client bị break!

Có versioning:
  /api/v1/tasks → format cũ (backward compatible)
  /api/v2/tasks → format mới (client upgrade dần)
```

---

## 7. Liên hệ code trong project

### File: `app/routers/tasks.py`

```python
router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.post("/", response_model=TaskResponse, status_code=201)
def create_task(task_data: TaskCreate, db = Depends(get_db)):
    service = TaskService(db)
    return service.create_task(task_data)

@router.get("/", response_model=TaskListResponse)
def get_tasks(db = Depends(get_db), skip=0, limit=10, completed=None):
    service = TaskService(db)
    return service.get_tasks(skip, limit, completed)

@router.get("/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db = Depends(get_db)):
    service = TaskService(db)
    return service.get_task(task_id)

@router.put("/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_data: TaskUpdate, db = Depends(get_db)):
    service = TaskService(db)
    return service.update_task(task_id, task_data)

@router.delete("/{task_id}", response_model=TaskResponse)
def delete_task(task_id: int, db = Depends(get_db)):
    service = TaskService(db)
    return service.delete_task(task_id)
```

### File: `app/main.py`

```python
from app.routers import tasks

app.include_router(tasks.router, prefix="/api/v1")
# Tất cả task routes có URL: /api/v1/tasks/...
```

### Full URL Map

```
POST   /api/v1/tasks          → create_task
GET    /api/v1/tasks          → get_tasks
GET    /api/v1/tasks/{id}     → get_task
PUT    /api/v1/tasks/{id}     → update_task
DELETE /api/v1/tasks/{id}     → delete_task
```

---

## 📝 Bài tập tự luyện

1. **Thêm endpoint**: `PATCH /tasks/{id}/toggle` — đảo trạng thái completed
2. **Pagination**: Thêm query params `sort_by` (title, created_at) và `order` (asc, desc)
3. **Search**: Thêm query param `search` — tìm tasks có title chứa keyword

---

> **Tiếp theo**: [Bài 9 - Testing với Pytest](09-testing-pytest.md)
