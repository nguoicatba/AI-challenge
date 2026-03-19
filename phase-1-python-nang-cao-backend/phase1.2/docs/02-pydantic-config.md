# 📘 Bài 2: Pydantic Settings & Configuration

## Mục lục
1. [Vấn đề cần giải quyết](#1-vấn-đề-cần-giải-quyết)
2. [Pydantic Settings là gì?](#2-pydantic-settings-là-gì)
3. [Thứ tự ưu tiên cấu hình](#3-thứ-tự-ưu-tiên-cấu-hình)
4. [Type Validation cho Config](#4-type-validation-cho-config)
5. [Pattern: Singleton với lru_cache](#5-pattern-singleton-với-lru_cache)
6. [File .env và bảo mật](#6-file-env-và-bảo-mật)
7. [Liên hệ code trong project](#7-liên-hệ-code-trong-project)

---

## 1. Vấn đề cần giải quyết

### Hardcode config — Sai lầm phổ biến

```python
# ❌ KHÔNG BAO GIỜ LÀM THẾ NÀY
app = FastAPI()
DATABASE_URL = "postgresql://user:password@localhost/mydb"  # Lộ mật khẩu!
SECRET_KEY = "super-secret-key"  # Lộ secret!
```

**Vấn đề**:
- 🔓 **Bảo mật**: Mật khẩu lưu trong source code → push lên Git = lộ
- 🔄 **Môi trường khác nhau**: Dev dùng SQLite, Production dùng PostgreSQL → phải sửa code?
- 🧪 **Testing**: Test cần DB riêng → lại sửa code?

### Giải pháp: Environment Variables

```python
import os

DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./dev.db")
SECRET_KEY = os.getenv("SECRET_KEY", "default-key")
```

**Tốt hơn**, nhưng vẫn có vấn đề:
- Không có **type checking** — `os.getenv()` luôn trả về `str | None`
- Không có **validation** — làm sao biết `DEBUG` phải là bool?
- **Scattered** — config rải rác khắp nơi trong code

---

## 2. Pydantic Settings là gì?

**`pydantic-settings`** giải quyết TẤT CẢ vấn đề trên:

```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    APP_NAME: str = "My App"           # str, có default
    DEBUG: bool = True                  # Tự convert "true" → True
    DATABASE_URL: str = "sqlite:///./db.sqlite3"
    SECRET_KEY: str = "change-me"
    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000"]
    
    model_config = {
        "env_file": ".env",
        "env_file_encoding": "utf-8",
        "case_sensitive": True,
    }
```

### Pydantic Settings = Pydantic BaseModel + Environment Variables

| Feature | BaseModel | BaseSettings |
|---------|-----------|-------------|
| Type validation | ✅ | ✅ |
| JSON parsing | ✅ | ✅ |
| Đọc env vars | ❌ | ✅ |
| Đọc .env file | ❌ | ✅ |
| Nested config | ✅ | ✅ |

---

## 3. Thứ tự ưu tiên cấu hình

Khi `Settings()` được tạo, giá trị mỗi field được xác định theo thứ tự (ưu tiên giảm dần):

```
1. Environment Variable    ← Ưu tiên cao nhất
2. File .env
3. Default value trong code ← Ưu tiên thấp nhất
```

### Ví dụ thực tế

```python
class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite:///./dev.db"  # (3) Default
```

```env
# .env file
DATABASE_URL=postgresql://user:pass@db:5432/mydb  # (2) .env
```

```bash
# Terminal
export DATABASE_URL=postgresql://prod:pass@prod-db:5432/prod  # (1) Env var
```

→ Kết quả: `settings.DATABASE_URL` = `"postgresql://prod:pass@prod-db:5432/prod"` (env var thắng)

### Tại sao thiết kế như vậy?

- **Dev**: Dùng default (`sqlite:///./dev.db`) — không cần setup gì
- **Staging**: Dùng `.env` file — config riêng cho staging
- **Production**: Dùng env vars — inject bởi Docker/K8s, không lưu file

---

## 4. Type Validation cho Config

### Tự động convert type

```python
class Settings(BaseSettings):
    DEBUG: bool = True
    PORT: int = 8000
    RATE_LIMIT: float = 10.5
    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000"]
```

```env
# .env - Tất cả đều là string
DEBUG=false          # → bool: False ✅
PORT=3000            # → int: 3000 ✅
RATE_LIMIT=20.5      # → float: 20.5 ✅
ALLOWED_ORIGINS=["http://localhost:3000","http://localhost:8000"]  # → list ✅
```

Pydantic Settings sẽ **tự động convert** string từ env var sang đúng type:
- `"false"` → `False`
- `"3000"` → `3000`
- `"[\"a\",\"b\"]"` → `["a", "b"]`

### Validation fail = App không chạy được

```env
PORT=not-a-number   # ❌ Không convert được thành int
```

```
pydantic_core._pydantic_core.ValidationError: 1 validation error for Settings
PORT
  Input should be a valid integer [type=int_parsing, ...]
```

**Đây là điều TỐT** — app crash ngay khi startup thay vì crash runtime khi user truy cập.

> **Nguyên tắc Fail Fast**: Phát hiện lỗi config sớm nhất có thể. Lỗi lúc startup dễ fix hơn lỗi lúc 2 giờ sáng trên production.

---

## 5. Pattern: Singleton với lru_cache

### Vấn đề: Tạo Settings nhiều lần

```python
# ❌ Tạo mới mỗi lần gọi → đọc .env file mỗi lần
def get_settings():
    return Settings()  # Mỗi lần gọi = 1 lần đọc .env

# Gọi 100 lần = đọc .env 100 lần!
```

### Giải pháp: `@lru_cache()`

```python
from functools import lru_cache

@lru_cache()
def get_settings() -> Settings:
    return Settings()

# Gọi lần 1: Tạo Settings, đọc .env → cache kết quả
# Gọi lần 2-100: Trả về cached instance → instant!
```

### `lru_cache` hoạt động thế nào?

```
Lần gọi 1:  get_settings()
                ↓
            Settings() → đọc .env, parse, validate
                ↓
            Cache: {(): Settings(...)}  ← Lưu vào cache
                ↓
            Return Settings(...)

Lần gọi 2:  get_settings()
                ↓
            Cache hit! → Return cached Settings(...)  ← Không đọc .env
```

**LRU = Least Recently Used** — cache có giới hạn, item ít dùng nhất bị xóa trước. `@lru_cache()` không có argument = unlimited cache size.

### Tại sao không dùng global variable?

```python
# ⚠️ Cũng hoạt động, nhưng...
settings = Settings()  # Tạo khi module được import
```

Vấn đề:
- Settings tạo **khi import** — trước cả khi app được cấu hình
- Khó **override** trong tests
- Không **lazy** — tạo ngay cả khi không dùng

`@lru_cache()` là **lazy initialization** — chỉ tạo khi thực sự cần.

---

## 6. File .env và bảo mật

### Cấu trúc file .env

```env
# =============================================
# ⚙️ Application Configuration
# =============================================

# App
APP_NAME=FastAPI Task Manager
APP_VERSION=1.0.0
DEBUG=true

# Database
DATABASE_URL=sqlite:///./tasks.db

# Security
SECRET_KEY=your-super-secret-key-here

# CORS
ALLOWED_ORIGINS=["http://localhost:3000","http://localhost:8000"]
```

### Bảo mật: KHÔNG commit .env

```gitignore
# .gitignore
.env
.env.local
.env.production
```

### Pattern: .env.example

```env
# .env.example — Commit file này để team biết cần config gì
APP_NAME=FastAPI Task Manager
DEBUG=true
DATABASE_URL=sqlite:///./tasks.db
SECRET_KEY=CHANGE_ME_IN_PRODUCTION  # ← Giá trị placeholder
```

### Quy tắc đặt tên env vars

| Quy tắc | Ví dụ |
|---------|-------|
| UPPER_SNAKE_CASE | `DATABASE_URL`, `SECRET_KEY` |
| Prefix theo nhóm | `DB_HOST`, `DB_PORT`, `DB_NAME` |
| Suffix theo type | `_URL`, `_KEY`, `_SECRET`, `_DIR` |

---

## 7. Liên hệ code trong project

### File: `app/config.py`

```python
class Settings(BaseSettings):
    # Nhóm 1: App settings
    APP_NAME: str = "FastAPI Task Manager"   # Hiển thị trong Swagger
    APP_VERSION: str = "1.0.0"               # Hiển thị trong Swagger
    DEBUG: bool = True                        # Toggle debug mode
    
    # Nhóm 2: Database
    DATABASE_URL: str = "sqlite:///./tasks.db"  # SQLite cho dev
    
    # Nhóm 3: Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    
    # Nhóm 4: CORS (Cross-Origin Resource Sharing)
    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000"]
    
    model_config = {
        "env_file": ".env",          # Đọc file .env
        "env_file_encoding": "utf-8", # Encoding UTF-8
        "case_sensitive": True,       # APP_NAME ≠ app_name
    }
```

### Cách sử dụng trong app

```python
# main.py
from app.config import get_settings

settings = get_settings()  # Cached singleton

app = FastAPI(
    title=settings.APP_NAME,       # "FastAPI Task Manager"
    version=settings.APP_VERSION,  # "1.0.0"
)
```

```python
# database.py
from app.config import get_settings

settings = get_settings()
engine = create_engine(settings.DATABASE_URL)  # SQLite hoặc PostgreSQL
```

### Flow toàn bộ

```
App startup
    ↓
get_settings() → lần đầu, tạo Settings:
    1. Đọc environment variables
    2. Đọc .env file
    3. Merge với defaults
    4. Validate types
    5. Cache kết quả
    ↓
settings.APP_NAME → "FastAPI Task Manager"
settings.DATABASE_URL → "sqlite:///./tasks.db"
settings.SECRET_KEY → "your-secret-key..."
```

---

## 📝 Bài tập tự luyện

1. **Thêm config**: Thêm `ITEMS_PER_PAGE: int = 20` vào Settings, dùng nó trong router
2. **Tạo .env**: Tạo file `.env` với `DEBUG=false` và kiểm tra `settings.DEBUG` có = `False` không
3. **Override**: Set env var `APP_NAME=Test App` rồi chạy app, xem Swagger title thay đổi không

---

> **Tiếp theo**: [Bài 3 - SQLAlchemy & Database](03-sqlalchemy-database.md)
