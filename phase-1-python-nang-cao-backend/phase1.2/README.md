# 🚀 Phase 1.2 - FastAPI Task Manager API

## 📖 Giới thiệu

Project này hướng dẫn xây dựng **REST API** hoàn chỉnh với **FastAPI** - framework Python hiện đại, nhanh nhất hiện tại.

### Bạn sẽ học được gì?

| STT | Chủ đề | File |
|-----|--------|------|
| 1 | FastAPI cơ bản & routing | `app/main.py` |
| 2 | Cấu hình với Pydantic Settings | `app/config.py` |
| 3 | SQLAlchemy ORM & Database | `app/database.py` |
| 4 | Models (ORM) | `app/models/task.py` |
| 5 | Schemas (Validation) | `app/schemas/task.py` |
| 6 | CRUD Endpoints | `app/routers/tasks.py` |
| 7 | Service Layer Pattern | `app/services/task_service.py` |
| 8 | Dependency Injection | `app/dependencies.py` |
| 9 | Custom Middleware | `app/middleware.py` |
| 10 | Unit Testing | `tests/test_tasks.py` |
| 11 | Docker containerization | `Dockerfile`, `docker-compose.yml` |

---

## 🏗️ Kiến trúc 3 tầng

```
Client Request
     ↓
┌─────────────┐
│   Router    │  ← Nhận request, trả response
│ (Controller)│
└──────┬──────┘
       ↓
┌─────────────┐
│   Service   │  ← Xử lý logic nghiệp vụ
│  (Business) │
└──────┬──────┘
       ↓
┌─────────────┐
│  Database   │  ← Truy vấn dữ liệu
│(Repository) │
└─────────────┘
```

---

## ⚡ Cài đặt & Chạy

### 1. Tạo virtual environment
```bash
cd phase1.2
python -m venv venv

# Windows
venv\Scripts\activate

# macOS/Linux
source venv/bin/activate
```

### 2. Cài đặt dependencies
```bash
pip install -r requirements.txt
```

### 3. Chạy server
```bash
uvicorn app.main:app --reload --port 8000
```

### 4. Mở trình duyệt
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health

---

## 🧪 Chạy Tests

```bash
# Chạy tất cả tests
pytest -v

# Chạy test cụ thể
pytest tests/test_tasks.py -v

# Chạy với coverage
pytest --cov=app tests/
```

---

## 📡 API Endpoints

| Method | URL | Mô tả |
|--------|-----|--------|
| `GET` | `/` | Health check |
| `GET` | `/api/v1/tasks/` | Lấy danh sách tasks |
| `GET` | `/api/v1/tasks/{id}` | Lấy chi tiết 1 task |
| `POST` | `/api/v1/tasks/` | Tạo task mới |
| `PUT` | `/api/v1/tasks/{id}` | Cập nhật task |
| `DELETE` | `/api/v1/tasks/{id}` | Xóa task |

### Ví dụ cURL:

```bash
# Tạo task mới
curl -X POST http://localhost:8000/api/v1/tasks/ \
  -H "Content-Type: application/json" \
  -d '{"title": "Học FastAPI", "priority": "high"}'

# Lấy danh sách
curl http://localhost:8000/api/v1/tasks/

# Cập nhật task
curl -X PUT http://localhost:8000/api/v1/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Xóa task
curl -X DELETE http://localhost:8000/api/v1/tasks/1
```

---

## 📂 Cấu trúc thư mục

```
phase1.2/
├── app/
│   ├── __init__.py
│   ├── main.py            # FastAPI app instance & lifespan
│   ├── config.py           # Pydantic Settings
│   ├── database.py         # SQLAlchemy engine & session
│   ├── dependencies.py     # Shared dependencies (pagination, etc.)
│   ├── middleware.py        # Custom logging middleware
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py         # SQLAlchemy Task model
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── task.py         # Pydantic validation schemas
│   ├── routers/
│   │   ├── __init__.py
│   │   └── tasks.py        # CRUD API endpoints
│   └── services/
│       ├── __init__.py
│       └── task_service.py  # Business logic
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Test fixtures
│   └── test_tasks.py        # Unit tests
├── alembic/                  # DB migrations (placeholder)
├── .env                      # Environment variables
├── .env.example
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## 🐳 Chạy với Docker

```bash
# Build và chạy
docker-compose up -d

# Xem logs
docker-compose logs -f

# Dừng
docker-compose down
```

---

## 📚 Thứ tự học gợi ý

1. **`config.py`** → Hiểu cách quản lý cấu hình
2. **`database.py`** → Hiểu SQLAlchemy setup
3. **`models/task.py`** → Hiểu ORM models
4. **`schemas/task.py`** → Hiểu Pydantic validation (Model vs Schema)
5. **`services/task_service.py`** → Hiểu service layer pattern
6. **`routers/tasks.py`** → Hiểu CRUD endpoints
7. **`dependencies.py`** → Hiểu Dependency Injection
8. **`middleware.py`** → Hiểu middleware pattern
9. **`main.py`** → Hiểu cách gắn mọi thứ lại
10. **`tests/`** → Hiểu cách unit test FastAPI

---

## 🎯 Bài tập mở rộng

- [ ] Thêm endpoint tìm kiếm tasks theo keyword
- [ ] Thêm authentication (JWT)
- [ ] Đổi database sang PostgreSQL
- [ ] Thêm pagination metadata (page, total_pages)
- [ ] Deploy lên Railway hoặc Render
