"""
🗄️ Database - Kết nối cơ sở dữ liệu
=====================================
Setup SQLAlchemy engine, session, và base model.

📚 Kiến thức:
- Engine: quản lý connection pool đến database
- SessionLocal: factory để tạo database sessions
- Base: class cha cho tất cả models (ORM)
- get_db(): dependency injection pattern cho FastAPI

🔗 Docs:
- SQLAlchemy: https://docs.sqlalchemy.org/en/20/
- FastAPI + SQL: https://fastapi.tiangolo.com/tutorial/sql-databases/
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import get_settings

settings = get_settings()

# ==========================================
# 1. TẠO ENGINE
# ==========================================
# Engine là "trung tâm" kết nối đến database
# - connect_args={"check_same_thread": False} chỉ cần cho SQLite
#   (SQLite mặc định chỉ cho phép 1 thread truy cập)

engine = create_engine(
    settings.DATABASE_URL,
    connect_args={"check_same_thread": False},  # Chỉ cho SQLite!
    echo=settings.DEBUG,  # In SQL queries ra console khi debug
)

# ==========================================
# 2. TẠO SESSION FACTORY
# ==========================================
# SessionLocal là một "factory" - mỗi lần gọi SessionLocal() 
# sẽ tạo ra 1 session mới để tương tác với DB
#
# autocommit=False: phải gọi session.commit() thủ công
# autoflush=False: không tự động flush trước mỗi query

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)

# ==========================================
# 3. TẠO BASE CLASS
# ==========================================
# Tất cả model classes sẽ kế thừa từ Base
# SQLAlchemy sử dụng Base để theo dõi các tables

class Base(DeclarativeBase):
    """Base class cho tất cả SQLAlchemy models."""
    pass


# ==========================================
# 4. DEPENDENCY: GET DB SESSION
# ==========================================
def get_db():
    """
    FastAPI Dependency: Tạo và quản lý database session.
    
    📚 Pattern: "Session per Request"
    - Mỗi API request sẽ có 1 session riêng
    - Session tự động đóng sau khi request xử lý xong
    - Sử dụng `yield` để đảm bảo cleanup (finally block)
    
    Cách sử dụng trong router:
    ```python
    @router.get("/items")
    def get_items(db: Session = Depends(get_db)):
        return db.query(Item).all()
    ```
    """
    db = SessionLocal()
    try:
        yield db  # Trả về session cho route handler
    finally:
        db.close()  # Luôn đóng session, kể cả khi có lỗi
