# 📘 Bài 1: FastAPI Fundamentals - Nền tảng FastAPI

## Mục lục
1. [FastAPI là gì?](#1-fastapi-là-gì)
2. [ASGI vs WSGI](#2-asgi-vs-wsgi)
3. [Application Factory Pattern](#3-application-factory-pattern)
4. [Routing & Path Operations](#4-routing--path-operations)
5. [Lifespan Events](#5-lifespan-events)
6. [Auto-generated Documentation](#6-auto-generated-documentation)
7. [Liên hệ code trong project](#7-liên-hệ-code-trong-project)

---

## 1. FastAPI là gì?

**FastAPI** là một web framework hiện đại cho Python, được xây dựng trên nền tảng:
- **Starlette** — thư viện ASGI toolkit cho web (xử lý HTTP, WebSocket, routing)
- **Pydantic** — thư viện validation và serialization dữ liệu

### Tại sao chọn FastAPI?

| Đặc điểm | FastAPI | Flask | Django |
|-----------|---------|-------|--------|
| Async support | ✅ Native | ❌ Cần extension | ⚠️ Từ v3.1 |
| Type hints | ✅ Bắt buộc | ❌ Optional | ❌ Optional |
| Auto validation | ✅ Pydantic | ❌ Manual | ❌ Forms/DRF |
| Auto docs (Swagger) | ✅ Built-in | ❌ Cần extension | ❌ Cần DRF |
| Performance | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ | ⭐⭐ |

### Nguyên lý hoạt động

```
HTTP Request
    ↓
[Uvicorn - ASGI Server]    ← Nhận raw HTTP, chuyển thành ASGI event
    ↓
[Starlette - ASGI Framework] ← Routing, middleware pipeline
    ↓
[FastAPI - API Layer]       ← Validation, serialization, DI
    ↓
[Your Route Handler]        ← Business logic
    ↓
HTTP Response
```

---

## 2. ASGI vs WSGI

### WSGI (Web Server Gateway Interface) — Thế hệ cũ

WSGI là tiêu chuẩn **đồng bộ (synchronous)** dùng cho Flask, Django (trước v3.1):

```python
# WSGI - Mỗi request chặn 1 thread
def application(environ, start_response):
    # Phải đợi xong mới xử lý request tiếp
    result = do_something_slow()  # Block thread!
    start_response('200 OK', [('Content-Type', 'text/plain')])
    return [result.encode()]
```

**Vấn đề**: Khi gọi database hoặc API bên ngoài, thread bị **block** → không thể xử lý request khác → cần nhiều threads/processes → tốn RAM.

### ASGI (Asynchronous Server Gateway Interface) — Thế hệ mới

ASGI là tiêu chuẩn **bất đồng bộ (asynchronous)** dùng cho FastAPI, Starlette:

```python
# ASGI - Non-blocking I/O
async def application(scope, receive, send):
    # Trong lúc chờ DB, có thể xử lý request khác
    result = await do_something_slow()  # Non-blocking!
    await send({
        'type': 'http.response.body',
        'body': result.encode(),
    })
```

**Lợi ích**: Trong lúc chờ I/O (database, API call), event loop chuyển sang xử lý request khác → xử lý được **nhiều request cùng lúc** với ít tài nguyên hơn.

### So sánh trực quan

```
WSGI (Synchronous):
Thread 1: [Request A ████████████████] [Request B ████████████████]
                     ↑ Chờ DB              ↑ Chờ DB
→ Xử lý tuần tự, phải đợi xong mới tiếp request sau

ASGI (Asynchronous):
Event Loop: [Req A ██──██] [Req B ██──██] [Req C ██──██]
                    ↑ Chờ DB → chuyển sang Req B
→ Xử lý xen kẽ, tận dụng thời gian chờ I/O
```

### Khi nào dùng sync vs async trong FastAPI?

```python
# ✅ ASYNC - Dùng khi có I/O operations (DB, API calls, file read)
@app.get("/items")
async def get_items():
    items = await db.fetch_all()  # Non-blocking
    return items

# ✅ SYNC - Dùng khi chỉ có CPU-bound operations
# FastAPI tự động chạy trong thread pool
@app.get("/calculate")
def calculate():
    result = heavy_computation()  # CPU-bound, không cần await
    return {"result": result}
```

> **Lưu ý**: SQLAlchemy 1.x (dùng trong project này) chưa hỗ trợ async native. FastAPI sẽ tự động chạy sync functions trong thread pool, nên vẫn hoạt động tốt.

---

## 3. Application Factory Pattern

### Tạo FastAPI instance

```python
from fastapi import FastAPI

app = FastAPI(
    title="FastAPI Task Manager",
    version="1.0.0",
    description="API quản lý công việc",
)
```

`FastAPI()` là một **class kế thừa từ Starlette**. Khi bạn tạo `app = FastAPI(...)`:
1. Khởi tạo Starlette application (routing, middleware stack)
2. Tạo OpenAPI schema generator
3. Setup dependency injection container

### Đăng ký Router

```python
from app.routers import tasks

app.include_router(
    tasks.router,
    prefix="/api/v1",      # Prefix cho TẤT CẢ routes trong router
    tags=["Tasks"],        # Nhóm trong Swagger UI
)
```

**`include_router()`** hoạt động như thế nào:
- Lấy tất cả routes đã đăng ký trong `tasks.router`
- Thêm `prefix` vào đầu mỗi route path
- Kết quả: route `/tasks` trong router → `/api/v1/tasks` trong app

### Tại sao dùng Router thay vì đăng ký trực tiếp trên app?

```python
# ❌ KHÔNG NÊN - Mọi thứ dồn vào main.py
@app.get("/api/v1/tasks/")
def get_tasks(): ...

@app.post("/api/v1/tasks/")
def create_task(): ...

@app.get("/api/v1/users/")
def get_users(): ...

# ✅ NÊN - Tách theo module
# routers/tasks.py
router = APIRouter(prefix="/tasks")
@router.get("/")
def get_tasks(): ...

# routers/users.py
router = APIRouter(prefix="/users")
@router.get("/")
def get_users(): ...

# main.py
app.include_router(tasks.router, prefix="/api/v1")
app.include_router(users.router, prefix="/api/v1")
```

**Lợi ích**:
- **Separation of Concerns**: Mỗi file quản lý 1 resource
- **Scalability**: Dễ thêm module mới
- **Testability**: Test từng router độc lập
- **Team work**: Nhiều người làm song song

---

## 4. Routing & Path Operations

### Path Operation = HTTP Method + Path

```python
@app.get("/")        # GET  request đến /
@app.post("/items")  # POST request đến /items
@app.put("/items/1") # PUT  request đến /items/1
@app.delete("/items/1")  # DELETE request đến /items/1
```

Mỗi decorator `@app.get()`, `@app.post()`,... tạo một **path operation** — kết hợp giữa HTTP method và URL path.

### Path Parameters

```python
@router.get("/{task_id}")
def get_task(task_id: int):  # 👈 Tự động parse từ URL
    ...
```

FastAPI sẽ:
1. Extract `task_id` từ URL (ví dụ: `/tasks/42` → `task_id = 42`)
2. **Validate kiểu dữ liệu**: nếu client gửi `/tasks/abc` → tự động trả 422 error
3. **Convert type**: string `"42"` → int `42`

### Query Parameters

```python
@router.get("/")
def get_tasks(
    skip: int = Query(default=0, ge=0),          # >= 0
    limit: int = Query(default=10, ge=1, le=100), # 1 <= limit <= 100
    completed: bool | None = Query(default=None),  # Optional
):
    ...
```

- **`Query()`**: Khai báo parameter là query parameter (từ URL: `?skip=0&limit=10`)
- **`ge`, `le`**: Validation constraints (greater/equal, less/equal)  
- **`default=None`**: Biến parameter thành optional

### Request Body

```python
@router.post("/")
def create_task(task_data: TaskCreate):  # 👈 Tự parse từ JSON body
    ...
```

Khi parameter có type là **Pydantic model**, FastAPI tự động:
1. Đọc JSON body từ request
2. Parse thành Pydantic object
3. Validate tất cả fields
4. Nếu lỗi → trả 422 với chi tiết lỗi

### Response Model

```python
@router.get("/", response_model=TaskListResponse)
def get_tasks():
    return {"total": 10, "tasks": [...]}
```

**`response_model`** làm gì:
1. **Serialize**: Chuyển return value thành JSON theo schema
2. **Filter**: Chỉ trả về fields định nghĩa trong schema (loại bỏ fields thừa)
3. **Validate**: Đảm bảo response đúng format
4. **Documentation**: Tạo response schema trong Swagger

---

## 5. Lifespan Events

### Khái niệm

**Lifespan** là vòng đời của ứng dụng — code chạy khi app **khởi động** và **tắt**:

```python
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    # === STARTUP ===
    # Code chạy TRƯỚC khi app nhận request
    print("🚀 Starting up...")
    create_database_tables()
    
    yield  # ← App đang chạy, nhận requests
    
    # === SHUTDOWN ===
    # Code chạy KHI app tắt
    print("👋 Shutting down...")
    close_database_connections()

app = FastAPI(lifespan=lifespan)
```

### Tại sao dùng Lifespan thay vì `@app.on_event()`?

```python
# ❌ CŨ - Deprecated từ FastAPI 0.93+
@app.on_event("startup")
async def startup():
    create_tables()

@app.on_event("shutdown")
async def shutdown():
    close_connections()

# ✅ MỚI - Context manager pattern
@asynccontextmanager
async def lifespan(app: FastAPI):
    create_tables()       # startup
    yield
    close_connections()   # shutdown
```

**Lợi ích của lifespan**:
- **Shared state**: Biến tạo trong startup có thể dùng trong shutdown
- **Type safety**: IDE hiểu context tốt hơn
- **Testing**: Dễ test hơn (mock context manager)
- **Standard Python**: Dùng `asynccontextmanager` quen thuộc

### Trong project này

```python
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Tạo database tables khi app start."""
    Base.metadata.create_all(bind=engine)
    yield
```

`Base.metadata.create_all(bind=engine)` sẽ:
1. Đọc tất cả models kế thừa từ `Base` (ví dụ: `Task`)
2. Tạo SQL `CREATE TABLE IF NOT EXISTS`
3. Thực thi trên database engine

---

## 6. Auto-generated Documentation

FastAPI tự động tạo **2 loại documentation** từ code:

### Swagger UI (`/docs`)
- Interactive API documentation
- Có thể **thử gọi API trực tiếp** từ trình duyệt
- Hiển thị request/response schemas

### ReDoc (`/redoc`)
- Clean, readable documentation  
- Tốt cho **đọc reference**
- Hiển thị nested schemas rõ ràng

### Thông tin được generate từ đâu?

| Thông tin | Lấy từ |
|-----------|--------|
| Endpoint paths | `@router.get("/")`, `@router.post("/")` |
| Request body | Type hint: `task_data: TaskCreate` |
| Response body | `response_model=TaskResponse` |
| Query params | `Query(default=0, ge=0, description="...")` |
| Path params | Function parameter matching `{param}` in path |
| Descriptions | Function docstrings, `summary`, `description` params |
| Tags | `tags=["Tasks"]` trong `include_router()` |

---

## 7. Liên hệ code trong project

### File: `app/main.py`

```python
# 1. Lifespan — tạo DB tables khi startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

# 2. Tạo app instance
app = FastAPI(
    title=settings.APP_NAME,    # Từ config
    version=settings.APP_VERSION,
    lifespan=lifespan,
)

# 3. Đăng ký middleware (xử lý trước/sau mỗi request)
app.add_middleware(LoggingMiddleware)

# 4. Đăng ký router (nhóm endpoints)
app.include_router(tasks.router, prefix="/api/v1", tags=["Tasks"])

# 5. Root endpoints (health check)
@app.get("/")
def root():
    return {"message": "Welcome", "version": settings.APP_VERSION}
```

### Flow khi nhận request `GET /api/v1/tasks/`

```
1. Client gửi GET /api/v1/tasks/?skip=0&limit=10
2. Uvicorn nhận HTTP request, tạo ASGI scope
3. Starlette routing match: /api/v1 + /tasks + /
4. Middleware stack xử lý (LoggingMiddleware ghi log)
5. FastAPI inject dependencies (Depends(get_db) → tạo DB session)
6. FastAPI validate query params (skip >= 0, 1 <= limit <= 100)
7. Gọi get_tasks() function
8. Return value được serialize theo response_model
9. Middleware stack xử lý response (thêm X-Process-Time header)
10. Uvicorn gửi HTTP response về client
```

---

## 📝 Bài tập tự luyện

1. **Thêm route mới**: Tạo endpoint `GET /api/v1/tasks/stats` trả về thống kê (tổng task, đã hoàn thành, chưa hoàn thành)
2. **Thử query params**: Mở Swagger UI, thử gọi `GET /tasks?completed=true&skip=0&limit=5`
3. **Xem OpenAPI schema**: Truy cập `http://localhost:8000/openapi.json` và đọc JSON schema được generate

---

> **Tiếp theo**: [Bài 2 - Pydantic Settings & Configuration](02-pydantic-config.md)
