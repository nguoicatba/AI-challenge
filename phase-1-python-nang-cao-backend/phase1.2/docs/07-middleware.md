# 📘 Bài 7: Middleware — Xử lý trước/sau mỗi Request

## Mục lục
1. [Middleware là gì?](#1-middleware-là-gì)
2. [ASGI Middleware Pipeline](#2-asgi-middleware-pipeline)
3. [Viết Custom Middleware](#3-viết-custom-middleware)
4. [BaseHTTPMiddleware Pattern](#4-basehttpmiddleware-pattern)
5. [Các use case phổ biến](#5-các-use-case-phổ-biến)
6. [Middleware vs Dependencies](#6-middleware-vs-dependencies)
7. [Liên hệ code trong project](#7-liên-hệ-code-trong-project)

---

## 1. Middleware là gì?

**Middleware** là code chạy **TRƯỚC** khi request đến route handler và **SAU** khi response được tạo:

```
Client → [Middleware A] → [Middleware B] → Route Handler
                                              ↓
Client ← [Middleware A] ← [Middleware B] ← Response
```

### Ví dụ đời thực

```
Khách → [Bảo vệ] → [Lễ tân] → Phòng họp
                                    ↓
Khách ← [Bảo vệ] ← [Lễ tân] ← Kết thúc

Bảo vệ (Middleware A): Kiểm tra giấy tờ vào/ra
Lễ tân (Middleware B): Ghi sổ thời gian vào/ra
```

Middleware xử lý **cross-cutting concerns** — những logic áp dụng cho TẤT CẢ requests, không thuộc về riêng route nào.

---

## 2. ASGI Middleware Pipeline

### Thứ tự thực thi

```python
app = FastAPI()
app.add_middleware(MiddlewareA)  # Thêm trước
app.add_middleware(MiddlewareB)  # Thêm sau
```

**Thứ tự thực thi theo mô hình "Russian Doll" (búp bê Nga)**:

```
Request →  MiddlewareB (outer)
              → MiddlewareA (inner)
                  → Route Handler
                  ← Response
              ← MiddlewareA xử lý response
           ← MiddlewareB xử lý response
        → Client
```

> **Lưu ý**: Middleware thêm **SAU** lại chạy **TRƯỚC** (outer layer). Giống như bọc búp bê — cái bọc sau ở ngoài cùng.

### Tại sao thiết kế như vậy?

```python
# Middleware thêm cuối = chạy đầu tiên
app.add_middleware(AuthMiddleware)     # Layer 1 (inner)
app.add_middleware(LoggingMiddleware)  # Layer 2 (outer)

# Flow:
# 1. LoggingMiddleware ghi log request
# 2. AuthMiddleware kiểm tra auth
# 3. Route Handler xử lý
# 4. AuthMiddleware xử lý response (nếu cần)
# 5. LoggingMiddleware ghi log response
```

→ Logging luôn ghi log **TẤT CẢ** requests, kể cả requests bị Auth reject.

---

## 3. Viết Custom Middleware

### Cấu trúc cơ bản

```python
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

class MyMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        # ═══ BEFORE: Code chạy TRƯỚC route handler ═══
        print(f"→ Request: {request.method} {request.url}")
        
        # ═══ CALL NEXT: Chuyển request cho middleware/handler tiếp theo ═══
        response = await call_next(request)
        
        # ═══ AFTER: Code chạy SAU route handler ═══
        print(f"← Response: {response.status_code}")
        
        return response
```

### `call_next` là gì?

```python
response = await call_next(request)
```

`call_next` gọi **middleware tiếp theo** trong chain hoặc **route handler** nếu không còn middleware:

```
MyMiddleware.dispatch()
    ↓ call_next(request)
    ↓
    NextMiddleware.dispatch()  hoặc  route_handler()
    ↑
    ↑ return response
response = kết quả
```

---

## 4. BaseHTTPMiddleware Pattern

### LoggingMiddleware — Ghi log và đo thời gian

```python
import time
import logging

logger = logging.getLogger(__name__)

class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        # ═══ BEFORE ═══
        start_time = time.time()
        
        # Log request
        logger.info(f"→ {request.method} {request.url.path}")
        
        # ═══ PROCESS ═══
        response = await call_next(request)
        
        # ═══ AFTER ═══
        process_time = time.time() - start_time
        
        # Thêm header cho client biết thời gian xử lý
        response.headers["X-Process-Time"] = f"{process_time:.4f}"
        
        # Log response
        logger.info(
            f"← {request.method} {request.url.path} "
            f"status={response.status_code} "
            f"time={process_time:.4f}s"
        )
        
        return response
```

### Flow chi tiết

```
Request: GET /api/v1/tasks
    ↓
LoggingMiddleware (BEFORE):
    start_time = 1700000000.0000
    log: "→ GET /api/v1/tasks"
    ↓
call_next(request) → Route handler chạy → Response
    ↓
LoggingMiddleware (AFTER):
    process_time = 0.0234s
    response.headers["X-Process-Time"] = "0.0234"
    log: "← GET /api/v1/tasks status=200 time=0.0234s"
    ↓
Response → Client
    Headers: { X-Process-Time: "0.0234" }
```

---

## 5. Các use case phổ biến

### 5.1 CORS Middleware

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Frontend URL
    allow_credentials=True,
    allow_methods=["*"],         # GET, POST, PUT, DELETE
    allow_headers=["*"],         # Authorization, Content-Type
)
```

**CORS (Cross-Origin Resource Sharing)**: Cho phép frontend ở domain khác gọi API.

### 5.2 Authentication Middleware

```python
class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        # Bỏ qua routes không cần auth
        if request.url.path in ["/", "/docs", "/health"]:
            return await call_next(request)
        
        # Kiểm tra token
        token = request.headers.get("Authorization")
        if not token:
            return JSONResponse(
                status_code=401,
                content={"detail": "Missing token"}
            )
        
        return await call_next(request)
```

### 5.3 Rate Limiting Middleware

```python
from collections import defaultdict

class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, max_requests=100, window=60):
        super().__init__(app)
        self.max_requests = max_requests
        self.window = window
        self.requests = defaultdict(list)
    
    async def dispatch(self, request, call_next):
        client_ip = request.client.host
        # Kiểm tra số request trong window
        # Nếu vượt quá → trả 429 Too Many Requests
        ...
```

### 5.4 Error Handling Middleware

```python
class ErrorHandlerMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request, call_next):
        try:
            return await call_next(request)
        except Exception as e:
            logger.error(f"Unhandled error: {e}", exc_info=True)
            return JSONResponse(
                status_code=500,
                content={"detail": "Internal server error"}
            )
```

---

## 6. Middleware vs Dependencies

| Đặc điểm | Middleware | Dependencies (Depends) |
|-----------|-----------|----------------------|
| **Scope** | TẤT CẢ requests | Chỉ routes có `Depends()` |
| **Truy cập** | Raw request/response | Parsed params, body |
| **Timing** | Trước routing | Sau routing, trước handler |
| **Use case** | Logging, CORS, Auth | DB session, current user |
| **Modify response** | ✅ Headers, body | ❌ (chỉ input) |
| **Short-circuit** | ✅ Trả response sớm | ✅ Raise HTTPException |

### Khi nào dùng gì?

```
Cần áp dụng cho MỌI request?
  → Middleware (logging, CORS, security headers)

Cần áp dụng cho MỘT SỐ routes?
  → Dependencies (auth, pagination, DB session)

Cần modify response headers?
  → Middleware (X-Process-Time, X-Request-ID)

Cần inject data vào handler?
  → Dependencies (db session, current user)
```

---

## 7. Liên hệ code trong project

### File: `app/middleware.py`

```python
class LoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next) -> Response:
        start_time = time.time()
        
        # Log incoming request
        logger.info(f"📨 {request.method} {request.url.path}")
        
        # Process request
        response = await call_next(request)
        
        # Calculate and add process time
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = f"{process_time:.4f}"
        
        # Log completed request
        logger.info(
            f"📬 {request.method} {request.url.path} "
            f"- Status: {response.status_code} "
            f"- Time: {process_time:.4f}s"
        )
        
        return response
```

### File: `app/main.py` (đăng ký)

```python
from app.middleware import LoggingMiddleware

app.add_middleware(LoggingMiddleware)
```

### Kết quả trong terminal

```
INFO: 📨 GET /api/v1/tasks
INFO: 📬 GET /api/v1/tasks - Status: 200 - Time: 0.0156s
INFO: 📨 POST /api/v1/tasks
INFO: 📬 POST /api/v1/tasks - Status: 201 - Time: 0.0234s
```

### Response Headers

```http
HTTP/1.1 200 OK
Content-Type: application/json
X-Process-Time: 0.0156      ← Middleware thêm vào
```

---

## 📝 Bài tập tự luyện

1. **X-Request-ID**: Tạo middleware thêm UUID vào mỗi request → response header `X-Request-ID`
2. **Error counter**: Tạo middleware đếm số lượng 5xx errors
3. **Request size limit**: Tạo middleware reject request có body > 1MB

---

> **Tiếp theo**: [Bài 8 - CRUD Router & RESTful Endpoints](08-crud-router.md)
