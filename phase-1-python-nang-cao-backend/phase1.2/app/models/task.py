"""
📦 Task Model - SQLAlchemy ORM Model
=====================================
Định nghĩa cấu trúc bảng "tasks" trong database.

📚 Kiến thức:
- Model = 1 class Python tương ứng với 1 bảng trong DB
- Column = 1 cột trong bảng
- Relationship giúp liên kết giữa các bảng

🔗 Docs: https://docs.sqlalchemy.org/en/20/orm/mapping_styles.html
"""

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Text
from sqlalchemy.sql import func
from app.database import Base


class Task(Base):
    """
    Model đại diện cho bảng "tasks" trong database.
    
    📚 Giải thích các columns:
    
    | Column      | Type     | Mô tả                        |
    |-------------|----------|-------------------------------|
    | id          | Integer  | Primary key, tự tăng          |
    | title       | String   | Tiêu đề task (bắt buộc)      |
    | description | Text     | Mô tả chi tiết (tùy chọn)    |
    | completed   | Boolean  | Đã hoàn thành chưa?           |
    | priority    | String   | Mức ưu tiên: low/medium/high  |
    | created_at  | DateTime | Thời gian tạo (tự động)       |
    | updated_at  | DateTime | Thời gian cập nhật (tự động)  |
    """
    
    __tablename__ = "tasks"  # Tên bảng trong database
    
    # --- Primary Key ---
    id = Column(
        Integer, 
        primary_key=True, 
        index=True,  # Tạo index để query nhanh hơn
        autoincrement=True,
    )
    
    # --- Task Info ---
    title = Column(
        String(200),     # Giới hạn 200 ký tự
        nullable=False,  # Không được để trống
        index=True,      # Index để tìm kiếm nhanh
    )
    
    description = Column(
        Text,            # Text không giới hạn độ dài
        nullable=True,   # Có thể để trống
        default="",
    )
    
    completed = Column(
        Boolean, 
        default=False,   # Mặc định chưa hoàn thành
        nullable=False,
    )
    
    priority = Column(
        String(10),
        default="medium",  # low / medium / high
        nullable=False,
    )
    
    # --- Timestamps ---
    # server_default=func.now() → database tự set giá trị
    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),  # Tự động set khi tạo
    )
    
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),  # Tự động cập nhật khi edit
    )
    
    def __repr__(self):
        """Hiển thị đẹp khi print object."""
        return f"<Task(id={self.id}, title='{self.title}', completed={self.completed})>"
