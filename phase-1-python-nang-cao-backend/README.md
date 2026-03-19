# Phase 1 — Python Nâng cao & Backend

> ⏱️ **Thời gian:** 4–6 tuần | 📊 **Độ khó:** ⭐⭐ Intermediate

---

## 🎯 Mục tiêu Phase này

Sau khi hoàn thành Phase 1, bạn sẽ:
- ✅ Viết Python async/await, decorators, design patterns
- ✅ Build REST API production-ready với FastAPI
- ✅ Kết nối & thao tác database (PostgreSQL, Redis)
- ✅ Hiểu Docker cơ bản, deploy API lên container

---

## 📘 Tuần 1: Python Nâng cao

### Decorators
```python
import functools
import time
from typing import Callable, Any

# === Decorator cơ bản ===
def timer(func: Callable) -> Callable:
    """Đo thời gian chạy của function."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"⏱️ {func.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(1)
    return "done"

# === Decorator có tham số ===
def retry(max_attempts: int = 3, delay: float = 1.0):
    """Retry function nếu bị exception."""
    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        def wrapper(*args, **kwargs) -> Any:
            last_exception = None
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    last_exception = e
                    print(f"Attempt {attempt}/{max_attempts} failed: {e}")
                    if attempt < max_attempts:
                        time.sleep(delay)
            raise last_exception
        return wrapper
    return decorator

@retry(max_attempts=3, delay=0.5)
def unreliable_api_call():
    import random
    if random.random() < 0.7:
        raise ConnectionError("API timeout")
    return {"data": "success"}

# === Class decorator ===
def singleton(cls):
    """Đảm bảo chỉ có 1 instance."""
    instances = {}
    @functools.wraps(cls)
    def get_instance(*args, **kwargs):
        if cls not in instances:
            instances[cls] = cls(*args, **kwargs)
        return instances[cls]
    return get_instance

@singleton
class DatabaseConnection:
    def __init__(self, url: str):
        self.url = url
        print(f"Connected to {url}")
```

### Context Managers
```python
from contextlib import contextmanager
import time

# === Custom context manager (class-based) ===
class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.elapsed = time.perf_counter() - self.start
        print(f"⏱️ Elapsed: {self.elapsed:.4f}s")
        return False  # Không suppress exception

with Timer() as t:
    # do some work
    sum(range(1000000))
print(f"Total time: {t.elapsed}")

# === Context manager (generator-based) ===
@contextmanager
def managed_resource(name: str):
    print(f"🔓 Acquiring {name}")
    resource = {"name": name, "active": True}
    try:
        yield resource
    except Exception as e:
        print(f"❌ Error with {name}: {e}")
        raise
    finally:
        resource["active"] = False
        print(f"🔒 Released {name}")

with managed_resource("database") as db:
    print(f"Using {db['name']}")
```

### Async/Await & Asyncio
```python
import asyncio
import aiohttp
from typing import Optional

# === Cơ bản ===
async def fetch_data(url: str) -> dict:
    """Fetch data từ URL (non-blocking)."""
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as response:
            return await response.json()

# === Chạy nhiều tasks đồng thời ===
async def fetch_multiple_urls(urls: list[str]) -> list[dict]:
    """Fetch nhiều URLs cùng lúc (song song)."""
    async with aiohttp.ClientSession() as session:
        tasks = [fetch_one(session, url) for url in urls]
        results = await asyncio.gather(*tasks, return_exceptions=True)
    return results

async def fetch_one(session: aiohttp.ClientSession, url: str) -> dict:
    async with session.get(url) as response:
        return await response.json()

# === Semaphore (giới hạn đồng thời) ===
async def fetch_with_limit(urls: list[str], max_concurrent: int = 5):
    """Giới hạn số request đồng thời."""
    semaphore = asyncio.Semaphore(max_concurrent)
    
    async def fetch_limited(url: str):
        async with semaphore:
            return await fetch_data(url)
    
    return await asyncio.gather(*[fetch_limited(url) for url in urls])

# === Queue (producer-consumer pattern) ===
async def producer(queue: asyncio.Queue, items: list):
    for item in items:
        await queue.put(item)
        print(f"📤 Produced: {item}")
    await queue.put(None)  # Signal done

async def consumer(queue: asyncio.Queue, name: str):
    while True:
        item = await queue.get()
        if item is None:
            await queue.put(None)  # Pass signal to next consumer
            break
        print(f"📥 {name} consumed: {item}")
        await asyncio.sleep(0.1)  # Simulate work

async def main():
    queue = asyncio.Queue(maxsize=10)
    items = list(range(20))
    
    await asyncio.gather(
        producer(queue, items),
        consumer(queue, "Worker-1"),
        consumer(queue, "Worker-2"),
    )

# Chạy
asyncio.run(main())
```

### Design Patterns (Python style)
```python
from abc import ABC, abstractmethod
from typing import Protocol

# === Strategy Pattern ===
class EmbeddingStrategy(Protocol):
    def embed(self, text: str) -> list[float]: ...

class OpenAIEmbedding:
    def embed(self, text: str) -> list[float]:
        # Call OpenAI API
        return [0.1, 0.2, 0.3]

class LocalEmbedding:
    def embed(self, text: str) -> list[float]:
        # Use local model
        return [0.4, 0.5, 0.6]

class DocumentProcessor:
    def __init__(self, embedding: EmbeddingStrategy):
        self.embedding = embedding
    
    def process(self, doc: str) -> list[float]:
        return self.embedding.embed(doc)

# Dùng Strategy
processor = DocumentProcessor(embedding=OpenAIEmbedding())
result = processor.process("Hello World")


# === Factory Pattern ===
class VectorDB(ABC):
    @abstractmethod
    def insert(self, vectors: list) -> None: ...
    
    @abstractmethod
    def search(self, query: list, top_k: int) -> list: ...

class PineconeDB(VectorDB):
    def insert(self, vectors): print("Inserting to Pinecone")
    def search(self, query, top_k): return ["result1"]

class QdrantDB(VectorDB):
    def insert(self, vectors): print("Inserting to Qdrant")
    def search(self, query, top_k): return ["result2"]

def create_vector_db(provider: str, **kwargs) -> VectorDB:
    """Factory function tạo vector DB."""
    providers = {
        "pinecone": PineconeDB,
        "qdrant": QdrantDB,
    }
    if provider not in providers:
        raise ValueError(f"Unknown provider: {provider}")
    return providers[provider](**kwargs)

db = create_vector_db("qdrant")


# === Observer Pattern ===
class EventBus:
    def __init__(self):
        self._handlers: dict[str, list] = {}
    
    def on(self, event: str, handler: Callable):
        self._handlers.setdefault(event, []).append(handler)
    
    def emit(self, event: str, **kwargs):
        for handler in self._handlers.get(event, []):
            handler(**kwargs)

bus = EventBus()
bus.on("document_indexed", lambda doc_id: print(f"Indexed: {doc_id}"))
bus.emit("document_indexed", doc_id="doc_123")
```

### Pydantic (⭐ Dùng rất nhiều với FastAPI & AI)
```python
from pydantic import BaseModel, Field, field_validator, model_validator
from typing import Optional
from datetime import datetime
from enum import Enum

class Priority(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

class TaskCreate(BaseModel):
    """Schema tạo task mới."""
    title: str = Field(..., min_length=1, max_length=200, description="Tên task")
    description: Optional[str] = Field(None, max_length=1000)
    priority: Priority = Priority.MEDIUM
    tags: list[str] = Field(default_factory=list, max_length=10)
    
    @field_validator("title")
    @classmethod
    def title_must_not_be_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("Title cannot be empty or whitespace")
        return v.strip()
    
    @field_validator("tags")
    @classmethod
    def validate_tags(cls, v: list[str]) -> list[str]:
        return [tag.lower().strip() for tag in v if tag.strip()]

class TaskResponse(BaseModel):
    """Schema response cho task."""
    id: int
    title: str
    description: Optional[str]
    priority: Priority
    tags: list[str]
    completed: bool = False
    created_at: datetime
    
    model_config = {"from_attributes": True}  # Cho phép đọc từ ORM objects

# Sử dụng
task = TaskCreate(
    title="  Learn FastAPI  ",
    description="Build REST API",
    tags=["Python", "API", "  backend  "]
)
print(task.model_dump())
# {'title': 'Learn FastAPI', 'description': 'Build REST API', 
#  'priority': 'medium', 'tags': ['python', 'api', 'backend']}

print(task.model_dump_json(indent=2))  # JSON string
```

---

## 📘 Tuần 2–3: FastAPI

### Setup & Cấu trúc project
```
fastapi-project/
├── app/
│   ├── __init__.py
│   ├── main.py            # FastAPI app instance
│   ├── config.py           # Settings & config
│   ├── database.py         # Database connection
│   ├── models/             # SQLAlchemy models
│   │   ├── __init__.py
│   │   └── task.py
│   ├── schemas/            # Pydantic schemas
│   │   ├── __init__.py
│   │   └── task.py
│   ├── routers/            # API routes
│   │   ├── __init__.py
│   │   └── tasks.py
│   ├── services/           # Business logic
│   │   ├── __init__.py
│   │   └── task_service.py
│   ├── dependencies.py     # Shared dependencies
│   └── middleware.py       # Custom middleware
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   └── test_tasks.py
├── alembic/                # DB migrations
├── .env
├── .env.example
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
└── README.md
```

### app/config.py
```python
from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    app_name: str = "Task API"
    debug: bool = False
    database_url: str = "postgresql+asyncpg://user:pass@localhost/dbname"
    redis_url: str = "redis://localhost:6379"
    secret_key: str = "change-me-in-production"
    api_key: str = ""
    
    model_config = {"env_file": ".env"}

@lru_cache()
def get_settings() -> Settings:
    return Settings()
```

### app/main.py
```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
from app.config import get_settings
from app.routers import tasks
from app.database import engine, Base

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    print("🚀 Application started")
    yield
    # Shutdown
    await engine.dispose()
    print("👋 Application stopped")

settings = get_settings()

app = FastAPI(
    title=settings.app_name,
    version="1.0.0",
    description="Task Management API",
    lifespan=lifespan,
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes
app.include_router(tasks.router, prefix="/api/v1")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}
```

### app/database.py
```python
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase
from app.config import get_settings

settings = get_settings()

engine = create_async_engine(settings.database_url, echo=settings.debug)
async_session = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

async def get_db() -> AsyncSession:
    async with async_session() as session:
        try:
            yield session
            await session.commit()
        except Exception:
            await session.rollback()
            raise
```

### app/models/task.py
```python
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text, ARRAY
from sqlalchemy.sql import func
from app.database import Base

class Task(Base):
    __tablename__ = "tasks"
    
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)
    priority = Column(String(20), default="medium")
    tags = Column(ARRAY(String), default=[])
    completed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
```

### app/routers/tasks.py
```python
from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from typing import Optional
from app.database import get_db
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskResponse, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])

@router.get("/", response_model=list[TaskResponse])
async def list_tasks(
    completed: Optional[bool] = None,
    priority: Optional[str] = None,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: AsyncSession = Depends(get_db),
):
    """Lấy danh sách tasks với filter & pagination."""
    query = select(Task)
    if completed is not None:
        query = query.where(Task.completed == completed)
    if priority:
        query = query.where(Task.priority == priority)
    query = query.offset(skip).limit(limit).order_by(Task.created_at.desc())
    
    result = await db.execute(query)
    return result.scalars().all()

@router.post("/", response_model=TaskResponse, status_code=201)
async def create_task(
    task_data: TaskCreate,
    db: AsyncSession = Depends(get_db),
):
    """Tạo task mới."""
    task = Task(**task_data.model_dump())
    db.add(task)
    await db.flush()
    await db.refresh(task)
    return task

@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(
    task_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Lấy task theo ID."""
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.patch("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: int,
    task_data: TaskUpdate,
    db: AsyncSession = Depends(get_db),
):
    """Cập nhật task."""
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    update_data = task_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)
    
    await db.flush()
    await db.refresh(task)
    return task

@router.delete("/{task_id}", status_code=204)
async def delete_task(
    task_id: int,
    db: AsyncSession = Depends(get_db),
):
    """Xóa task."""
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    await db.delete(task)
```

### Authentication (JWT)
```python
# app/auth.py
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from datetime import datetime, timedelta
from app.config import get_settings

security = HTTPBearer()
settings = get_settings()

def create_access_token(data: dict, expires_delta: timedelta = timedelta(hours=24)) -> str:
    to_encode = data.copy()
    to_encode["exp"] = datetime.utcnow() + expires_delta
    return jwt.encode(to_encode, settings.secret_key, algorithm="HS256")

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> dict:
    try:
        payload = jwt.decode(
            credentials.credentials,
            settings.secret_key,
            algorithms=["HS256"],
        )
        return payload
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
        )

# Sử dụng trong router
@router.get("/me/tasks")
async def my_tasks(
    current_user: dict = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    return await get_user_tasks(db, current_user["user_id"])
```

### Testing FastAPI
```python
# tests/conftest.py
import pytest
from httpx import AsyncClient, ASGITransport
from app.main import app

@pytest.fixture
async def client():
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as ac:
        yield ac

# tests/test_tasks.py
import pytest

@pytest.mark.asyncio
async def test_create_task(client: AsyncClient):
    response = await client.post("/api/v1/tasks/", json={
        "title": "Test Task",
        "priority": "high",
    })
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["priority"] == "high"
    assert data["completed"] is False

@pytest.mark.asyncio
async def test_list_tasks(client: AsyncClient):
    response = await client.get("/api/v1/tasks/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

@pytest.mark.asyncio
async def test_task_not_found(client: AsyncClient):
    response = await client.get("/api/v1/tasks/99999")
    assert response.status_code == 404
```

---

## 📘 Tuần 4: Docker & Database nâng cao

### Docker
```dockerfile
# Dockerfile
FROM python:3.11-slim as base

WORKDIR /app

# Cài dependencies trước (cache layer)
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY app/ app/

# Non-root user (security best practice)
RUN useradd --create-home appuser
USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

```yaml
# docker-compose.yml
version: "3.8"

services:
  api:
    build: .
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql+asyncpg://postgres:password@db:5432/taskdb
      - REDIS_URL=redis://redis:6379
    depends_on:
      db:
        condition: service_healthy
      redis:
        condition: service_started

  db:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: taskdb
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
    ports:
      - "5432:5432"
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-CMD", "pg_isready", "-U", "postgres"]
      interval: 5s
      timeout: 5s
      retries: 5

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

volumes:
  pgdata:
```

```bash
# Docker commands
docker-compose up -d          # Chạy tất cả services
docker-compose logs -f api    # Xem logs
docker-compose down           # Dừng tất cả
docker-compose exec api bash  # Vào container
```

### Redis Caching
```python
# app/cache.py
import redis.asyncio as redis
import json
from typing import Optional
from app.config import get_settings

settings = get_settings()
redis_client = redis.from_url(settings.redis_url)

async def cache_get(key: str) -> Optional[dict]:
    data = await redis_client.get(key)
    return json.loads(data) if data else None

async def cache_set(key: str, value: dict, ttl: int = 300) -> None:
    await redis_client.set(key, json.dumps(value), ex=ttl)

async def cache_delete(key: str) -> None:
    await redis_client.delete(key)

# Sử dụng trong router
@router.get("/{task_id}")
async def get_task(task_id: int, db: AsyncSession = Depends(get_db)):
    # Check cache trước
    cached = await cache_get(f"task:{task_id}")
    if cached:
        return cached
    
    # Query DB
    task = await db.get(Task, task_id)
    if not task:
        raise HTTPException(404)
    
    # Cache kết quả
    result = TaskResponse.model_validate(task).model_dump()
    await cache_set(f"task:{task_id}", result, ttl=300)
    return result
```

---

## 📝 Bài tập tổng hợp Phase 1

### Project: URL Shortener API
```
Tính năng:
├── POST /shorten  — Tạo short URL
├── GET /{code}    — Redirect đến URL gốc
├── GET /stats/{code} — Xem thống kê click
├── JWT authentication
├── Redis cache cho redirect
├── PostgreSQL lưu URLs
├── Rate limiting (10 req/min cho anonymous)
├── Docker + docker-compose
└── 80%+ test coverage
```

---

## 🏁 Checklist hoàn thành Phase 1

- [ ] Viết decorators, context managers thành thạo
- [ ] Async/await, asyncio.gather, semaphore
- [ ] Design patterns: Strategy, Factory, Observer
- [ ] Pydantic models & data validation
- [ ] FastAPI: CRUD, auth, middleware, dependencies
- [ ] SQLAlchemy async + Alembic migrations
- [ ] Redis caching
- [ ] Docker + docker-compose
- [ ] Unit + integration tests (pytest, httpx)
- [ ] URL Shortener project hoàn thành

---

## ➡️ Tiếp theo: [Phase 2 — Nền tảng AI / ML](../phase-2-nen-tang-ai-ml/README.md)
