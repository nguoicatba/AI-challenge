"""
🧪 Conftest - Test Configuration
=================================
File đặc biệt của pytest, chứa fixtures dùng chung cho tất cả tests.

📚 Kiến thức:
- conftest.py được pytest tự động tìm và load
- Fixtures = setup/teardown functions cho tests
- override_dependency: thay thế real DB bằng test DB

🔗 Docs:
- pytest: https://docs.pytest.org/en/stable/
- FastAPI Testing: https://fastapi.tiangolo.com/tutorial/testing/
"""

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.main import app
from app.database import Base, get_db


# ==========================================
# 1. TEST DATABASE SETUP
# ==========================================
# Dùng SQLite in-memory cho tests (nhanh, ko lưu file)
TEST_DATABASE_URL = "sqlite:///./test.db"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine,
)


# ==========================================
# 2. FIXTURES
# ==========================================
@pytest.fixture(scope="function")
def db_session():
    """
    Fixture: Tạo fresh database cho mỗi test.
    
    📚 scope="function": 
    - Mỗi test function sẽ có DB riêng
    - Tables được tạo mới và xóa sau mỗi test
    - Đảm bảo tests độc lập, không ảnh hưởng nhau
    """
    # Tạo tables
    Base.metadata.create_all(bind=test_engine)
    
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        # Xóa tables sau mỗi test
        Base.metadata.drop_all(bind=test_engine)


@pytest.fixture(scope="function")
def client(db_session):
    """
    Fixture: Tạo test client với test database.
    
    📚 Dependency Override:
    - Thay thế get_db() (real DB) bằng test DB
    - Tất cả routes sẽ dùng test DB thay vì real DB
    
    TestClient:
    - Giống requests library nhưng gọi trực tiếp đến app
    - Không cần chạy server thật
    """
    def override_get_db():
        try:
            yield db_session
        finally:
            db_session.close()
    
    # Override dependency
    app.dependency_overrides[get_db] = override_get_db
    
    # Tạo test client
    with TestClient(app) as test_client:
        yield test_client
    
    # Cleanup: xóa override
    app.dependency_overrides.clear()
