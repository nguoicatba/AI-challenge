# 📝 Phase 1 — Bài tập chi tiết

> Python nâng cao, FastAPI, Database, Docker

---

## Bài 1: Decorator Collection
**Mục tiêu:** Viết decorators thực tế

```python
# === YÊU CẦU ===
# Viết 4 decorators sau:
#
# 1. @timer — Đo thời gian chạy function, in ra console
#
# 2. @retry(max_attempts=3, delay=1.0) — Tự động retry khi exception
#    - In ra "Attempt 1/3 failed: <error>"
#    - Đợi delay giây giữa mỗi lần retry
#    - Raise exception cuối cùng nếu hết attempts
#
# 3. @cache — Lưu kết quả vào dict, trả cached result nếu cùng input
#    - In "Cache HIT" hoặc "Cache MISS"
#
# 4. @validate_types — Kiểm tra type hints lúc runtime
#    - Raise TypeError nếu argument không đúng type
#
# Test từng decorator với ví dụ cụ thể

# === OUTPUT MẪU ===
# @timer
# ⏱️ slow_function took 1.0023s
#
# @retry
# Attempt 1/3 failed: Connection error
# Attempt 2/3 failed: Connection error
# ✅ Success on attempt 3
#
# @cache
# Cache MISS for fibonacci(10)
# Cache HIT for fibonacci(10)
```

---

## Bài 2: Async Web Scraper
**Mục tiêu:** async/await, aiohttp, asyncio.gather

```python
# === YÊU CẦU ===
# 1. Viết async function fetch_url(url) → dict:
#    - Trả về {"url": url, "status": 200, "size": 1234, "time_ms": 50}
#
# 2. Viết async function fetch_multiple(urls, max_concurrent=5):
#    - Fetch nhiều URLs đồng thời
#    - Giới hạn đồng thời bằng Semaphore
#    - Trả về list of results
#
# 3. So sánh thời gian: sync vs async cho 10 URLs
#
# Test URLs (public APIs):
# - https://httpbin.org/delay/1
# - https://jsonplaceholder.typicode.com/posts/1
# - https://api.github.com

# pip install aiohttp

# === OUTPUT MẪU ===
# 🔄 Sync: 10 URLs in 10.5s
# ⚡ Async: 10 URLs in 2.1s (5x faster)
#
# Results:
# ✅ httpbin.org        | 200 | 1.2KB | 1050ms
# ✅ jsonplaceholder    | 200 | 0.3KB | 85ms
# ❌ invalid-url.com    | Error: Cannot connect
```

---

## Bài 3: FastAPI Todo API ⭐ (Project chính)
**Mục tiêu:** FastAPI CRUD hoàn chỉnh

```python
# === YÊU CẦU ===
# Build REST API quản lý Todo với FastAPI
#
# Endpoints:
# POST   /api/todos           — Tạo todo mới
# GET    /api/todos           — Lấy danh sách (filter, pagination)
# GET    /api/todos/{id}      — Lấy 1 todo
# PATCH  /api/todos/{id}      — Cập nhật todo
# DELETE /api/todos/{id}      — Xóa todo
# POST   /api/todos/{id}/complete — Đánh dấu hoàn thành
#
# Features:
# ✅ Pydantic models (request/response validation)
# ✅ Query parameters: ?completed=true&priority=high&page=1&limit=10
# ✅ Error handling (404, 422, 500)
# ✅ Auto Swagger docs (/docs)
# ✅ SQLite database (dùng SQLAlchemy hoặc đơn giản dùng JSON file)
#
# Bonus:
# - JWT authentication (POST /api/auth/login)
# - Rate limiting
# - CORS middleware

# === CẤU TRÚC ===
# todo-api/
# ├── app/
# │   ├── main.py
# │   ├── models.py      (Pydantic schemas)
# │   ├── database.py     (SQLite/JSON storage)
# │   └── routers/
# │       └── todos.py
# ├── tests/
# │   └── test_todos.py
# ├── requirements.txt
# └── README.md

# === TEST ===
# Dùng httpx hoặc TestClient
# pytest tests/ -v --cov=app
```

---

## Bài 4: URL Shortener
**Mục tiêu:** FastAPI + Database + Redis cache

```python
# === YÊU CẦU ===
# Build URL Shortener service
#
# Endpoints:
# POST /shorten          — {"url": "https://long-url.com"} → {"short": "abc123", "full_url": "..."}
# GET  /{code}           — Redirect đến URL gốc (302)
# GET  /stats/{code}     — {"clicks": 42, "created_at": "...", "original_url": "..."}
#
# Features:
# ✅ Tạo short code ngẫu nhiên (6 ký tự)
# ✅ Kiểm tra URL hợp lệ
# ✅ Đếm số lần click
# ✅ SQLite lưu URLs
# ✅ Cache URLs phổ biến (dùng Python dict nếu chưa có Redis)
# ✅ Custom short code (optional)
# ✅ Expiration date (optional)

# === TEST COMMANDS ===
# curl -X POST http://localhost:8000/shorten -d '{"url":"https://google.com"}'
# → {"short_code":"abc123","short_url":"http://localhost:8000/abc123"}
# curl -L http://localhost:8000/abc123
# → Redirects to google.com
```

---

## Bài 5: Docker Practice
**Mục tiêu:** Dockerize FastAPI app

```dockerfile
# === YÊU CẦU ===
# 1. Viết Dockerfile cho Todo API (bài 3):
#    - Multi-stage build
#    - Non-root user
#    - Health check
#    - Tối ưu layer caching
#
# 2. Viết docker-compose.yml:
#    - api service (FastAPI)
#    - db service (PostgreSQL) — hoặc dùng SQLite volume
#
# 3. Test:
#    - docker-compose up -d
#    - curl http://localhost:8000/health
#    - curl http://localhost:8000/docs
#    - docker-compose logs -f api
```

---

## 🏁 Tổng kết Phase 1

| # | Bài tập | Độ khó | Kỹ năng |
|---|---------|--------|---------|
| 1 | Decorator Collection | ⭐⭐ | Decorators, closures |
| 2 | Async Web Scraper | ⭐⭐⭐ | async/await, aiohttp |
| 3 | **FastAPI Todo API** | ⭐⭐⭐ | FastAPI, Pydantic, DB |
| 4 | URL Shortener | ⭐⭐⭐ | FastAPI, caching |
| 5 | Docker Practice | ⭐⭐ | Docker, compose |

> ✅ **Hoàn thành ≥ 4/5 bài** → Sẵn sàng chuyển sang Phase 2!
