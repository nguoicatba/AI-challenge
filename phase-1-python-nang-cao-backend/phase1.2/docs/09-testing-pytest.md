# 📘 Bài 9: Testing với Pytest — Kiểm thử API

## Mục lục
1. [Tại sao cần Testing?](#1-tại-sao-cần-testing)
2. [Pytest Fundamentals](#2-pytest-fundamentals)
3. [Fixtures — Setup và Teardown](#3-fixtures--setup-và-teardown)
4. [TestClient — Test FastAPI](#4-testclient--test-fastapi)
5. [Test Database — Isolation](#5-test-database--isolation)
6. [Test CRUD Operations](#6-test-crud-operations)
7. [Liên hệ code trong project](#7-liên-hệ-code-trong-project)

---

## 1. Tại sao cần Testing?

### Không có tests

```
Sửa code → Chạy thử → "Có vẻ OK" → Deploy → BUG!
                 ↑ Manual testing = chậm, thiếu sót
```

### Có tests

```
Sửa code → pytest (100 tests, 3 giây) → Tất cả PASS → Deploy → OK!
              ↑ Automated = nhanh, đầy đủ, đáng tin cậy
```

### Pyramid Testing

```
          /\
         /  \      E2E Tests (ít nhất)
        /────\     → Test toàn bộ flow
       /      \
      /────────\   Integration Tests (vừa phải)
     /          \  → Test các components làm việc cùng nhau
    /────────────\ Unit Tests (nhiều nhất)
   /              \→ Test từng function riêng lẻ
  /════════════════\
```

Trong project này: **Integration Tests** — test API endpoints với real database (test DB).

---

## 2. Pytest Fundamentals

### Cấu trúc test function

```python
# test functions BẮT BUỘC bắt đầu bằng "test_"
def test_something():
    # Arrange — Chuẩn bị
    data = {"title": "Test"}
    
    # Act — Thực hiện
    result = create_task(data)
    
    # Assert — Kiểm tra
    assert result.title == "Test"
    assert result.id is not None
```

### Assert — Kiểm tra kết quả

```python
# So sánh giá trị
assert response.status_code == 200
assert data["title"] == "Test"

# Kiểm tra kiểu
assert isinstance(result, Task)

# Kiểm tra in/not in
assert "title" in response.json()
assert "password" not in response.json()

# Kiểm tra boolean
assert task.completed is True
assert task.deleted is False

# Kiểm tra length
assert len(tasks) == 3
```

### Chạy tests

```bash
# Chạy tất cả tests
pytest

# Chạy với verbose output
pytest -v

# Chạy file cụ thể
pytest tests/test_tasks.py

# Chạy test function cụ thể
pytest tests/test_tasks.py::test_create_task

# Chạy với print output
pytest -s
```

---

## 3. Fixtures — Setup và Teardown

### Fixture là gì?

**Fixture** = hàm "chuẩn bị" chạy TRƯỚC test function, cung cấp data/resources.

```python
import pytest

@pytest.fixture
def sample_task():
    """Fixture: Tạo sample task data."""
    return {"title": "Test Task", "description": "Test description"}

def test_create_task(sample_task):
    #                  ↑ Pytest tự inject fixture
    assert sample_task["title"] == "Test Task"
```

### Fixture Scope

```python
@pytest.fixture(scope="function")   # Mặc định: tạo mới mỗi test
@pytest.fixture(scope="module")     # Tạo 1 lần cho cả file
@pytest.fixture(scope="session")    # Tạo 1 lần cho toàn bộ test suite
```

### Yield Fixture — Setup & Teardown

```python
@pytest.fixture
def db_session():
    # ═══ SETUP ═══
    db = TestSessionLocal()
    
    yield db   # ← Inject vào test function
    
    # ═══ TEARDOWN ═══ (chạy SAU test xong)
    db.rollback()
    db.close()
```

### conftest.py — Shared Fixtures

```python
# tests/conftest.py — Dùng chung cho TẤT CẢ tests
@pytest.fixture
def db_session():
    ...

@pytest.fixture
def client(db_session):
    ...
```

`conftest.py` đặt ở thư mục `tests/` → Tất cả files trong `tests/` đều dùng được fixtures này.

---

## 4. TestClient — Test FastAPI

### TestClient

```python
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_root():
    response = client.get("/")           # Gọi GET /
    assert response.status_code == 200
    data = response.json()               # Parse JSON response
    assert data["message"] == "Task Manager API"
```

### TestClient KHÔNG cần server thật

```
Production:
    Browser → HTTP → Uvicorn → FastAPI → Response

Testing:
    TestClient → (internal) → FastAPI → Response
                  ↑ Không qua network, rất nhanh
```

### Test CRUD Operations

```python
# POST — Tạo mới
def test_create_task(client):
    response = client.post(
        "/api/v1/tasks",
        json={"title": "Learn Testing", "description": "Important"}
    )
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Learn Testing"
    assert data["id"] is not None

# GET — Lấy danh sách
def test_get_tasks(client):
    response = client.get("/api/v1/tasks")
    assert response.status_code == 200
    data = response.json()
    assert "tasks" in data
    assert "total" in data

# GET — Lấy theo ID
def test_get_task(client):
    response = client.get("/api/v1/tasks/1")
    assert response.status_code == 200

# PUT — Update
def test_update_task(client):
    response = client.put(
        "/api/v1/tasks/1",
        json={"title": "Updated Title"}
    )
    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"

# DELETE — Xóa
def test_delete_task(client):
    response = client.delete("/api/v1/tasks/1")
    assert response.status_code == 200
```

---

## 5. Test Database — Isolation

### Vấn đề: Test KHÔNG nên ảnh hưởng real database

```python
# ❌ Test modify real DB
def test_create_task():
    # Insert vào production DB → Dữ liệu test lẫn với real data!
```

### Giải pháp: Test Database riêng biệt

```python
# tests/conftest.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Test dùng SQLite in-memory (tạo DB mới mỗi session)
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}
)
TestSessionLocal = sessionmaker(bind=engine)
```

### Override Dependencies cho Test

```python
from app.main import app
from app.dependencies import get_db

@pytest.fixture
def db_session():
    Base.metadata.create_all(bind=engine)  # Tạo tables
    db = TestSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)  # XÓA tables

@pytest.fixture
def client(db_session):
    def override_get_db():
        try:
            yield db_session
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db  # 🔑 Override!
    
    with TestClient(app) as test_client:
        yield test_client
    
    app.dependency_overrides.clear()
```

### `dependency_overrides` là gì?

```python
app.dependency_overrides[get_db] = override_get_db
```

Nói với FastAPI: "Khi nào cần `get_db`, dùng `override_get_db` thay thế."

```
Production:  Depends(get_db) → PostgreSQL session
Testing:     Depends(get_db) → SQLite test session (overridden)
```

→ API code **KHÔNG THAY ĐỔI**, nhưng DB khác nhau tùy environment.

---

## 6. Test CRUD Operations

### Test pattern: AAA (Arrange-Act-Assert)

```python
def test_create_task(client):
    # Arrange — Chuẩn bị dữ liệu
    task_data = {
        "title": "Test Task",
        "description": "Test Description"
    }
    
    # Act — Thực hiện hành động
    response = client.post("/api/v1/tasks", json=task_data)
    
    # Assert — Kiểm tra kết quả
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["completed"] is False      # Default value
    assert "id" in data                    # Auto-generated
    assert "created_at" in data            # Auto-generated
```

### Test Error Cases

```python
def test_get_nonexistent_task(client):
    """Test 404 cho task không tồn tại."""
    response = client.get("/api/v1/tasks/9999")
    assert response.status_code == 404
    assert "not found" in response.json()["detail"].lower()

def test_create_task_missing_title(client):
    """Test validation error khi thiếu title."""
    response = client.post("/api/v1/tasks", json={})
    assert response.status_code == 422  # Validation error
```

### Test Filters

```python
def test_filter_completed_tasks(client):
    # Arrange: tạo tasks
    client.post("/api/v1/tasks", json={"title": "Task 1"})
    client.post("/api/v1/tasks", json={"title": "Task 2"})
    
    # Mark task 1 as completed
    client.put("/api/v1/tasks/1", json={"completed": True})
    
    # Act: filter completed
    response = client.get("/api/v1/tasks?completed=true")
    
    # Assert
    data = response.json()
    assert data["total"] == 1
    assert data["tasks"][0]["completed"] is True
```

---

## 7. Liên hệ code trong project

### File: `tests/conftest.py`

```python
# Setup test database (SQLite in-memory)
# Fixtures: db_session, client
# dependency_overrides cho get_db
```

### File: `tests/test_tasks.py`

```python
class TestCreateTask:
    def test_create_task_success(self, client): ...
    def test_create_task_minimal(self, client): ...

class TestGetTasks:
    def test_get_empty_tasks(self, client): ...
    def test_get_tasks_with_data(self, client): ...
    def test_pagination(self, client): ...
    def test_filter_completed(self, client): ...

class TestGetTask:
    def test_get_task_success(self, client): ...
    def test_get_task_not_found(self, client): ...

class TestUpdateTask:
    def test_update_task_success(self, client): ...
    def test_partial_update(self, client): ...

class TestDeleteTask:
    def test_delete_task_success(self, client): ...
    def test_delete_task_not_found(self, client): ...
```

### Chạy tests

```bash
# Tất cả tests
pytest -v

# Chỉ task tests
pytest tests/test_tasks.py -v

# Chỉ create tests
pytest tests/test_tasks.py::TestCreateTask -v

# Với coverage report
pytest --cov=app --cov-report=html
```

---

## 📝 Bài tập tự luyện

1. **Edge case**: Viết test cho `PUT` với data rỗng `{}`
2. **Ordering**: Test rằng tasks trả về theo thứ tự `created_at`
3. **Concurrent**: Tạo 100 tasks, kiểm tra pagination (skip=50, limit=10)

---

> **Tiếp theo**: [Bài 10 - Project Structure](10-project-structure.md)
