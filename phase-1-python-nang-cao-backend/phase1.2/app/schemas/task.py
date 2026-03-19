"""
📋 Task Schemas - Pydantic Validation Schemas
===============================================
Định nghĩa cấu trúc dữ liệu cho request/response.

📚 Kiến thức quan trọng:
- Schema ≠ Model
  - Model (SQLAlchemy) = cấu trúc bảng trong DB
  - Schema (Pydantic) = cấu trúc dữ liệu cho API (request/response)
  
- Tại sao tách riêng?
  1. Bảo mật: Không expose hết thông tin DB ra ngoài
  2. Validation: Kiểm tra dữ liệu đầu vào
  3. Documentation: Tự động tạo API docs
  4. Flexibility: Request và Response có thể khác nhau

🔗 Docs: https://docs.pydantic.dev/latest/
"""

from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime
from enum import Enum


# ==========================================
# 1. ENUMS - Các giá trị cố định
# ==========================================
class PriorityEnum(str, Enum):
    """
    Enum cho mức ưu tiên.
    Kế thừa cả str và Enum để có thể dùng trong JSON.
    """
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"


# ==========================================
# 2. BASE SCHEMA - Schema gốc
# ==========================================
class TaskBase(BaseModel):
    """
    Schema gốc chứa các fields chung.
    Các schema khác sẽ kế thừa từ đây.
    
    📚 Field() giúp:
    - Thêm validation (min_length, max_length)
    - Thêm description cho API docs
    - Set default values
    """
    title: str = Field(
        ...,                    # ... = bắt buộc (required)
        min_length=1,           # Ít nhất 1 ký tự
        max_length=200,         # Tối đa 200 ký tự
        description="Tiêu đề của task",
        examples=["Học FastAPI"],
    )
    
    description: str | None = Field(
        default=None,
        max_length=1000,
        description="Mô tả chi tiết",
        examples=["Học cách tạo REST API với FastAPI"],
    )
    
    priority: PriorityEnum = Field(
        default=PriorityEnum.MEDIUM,
        description="Mức ưu tiên: low, medium, high",
    )


# ==========================================
# 3. CREATE SCHEMA - Dữ liệu khi tạo mới
# ==========================================
class TaskCreate(TaskBase):
    """
    Schema cho POST request - tạo task mới.
    
    📚 Kế thừa từ TaskBase, không cần thêm fields.
    Client chỉ cần gửi: title, description, priority
    (completed, id, timestamps do server tự tạo)
    """
    pass


# ==========================================
# 4. UPDATE SCHEMA - Dữ liệu khi cập nhật
# ==========================================
class TaskUpdate(BaseModel):
    """
    Schema cho PUT/PATCH request - cập nhật task.
    
    📚 Tất cả fields đều optional (None) vì client
    có thể chỉ muốn cập nhật 1-2 fields thôi.
    """
    title: str | None = Field(
        default=None, 
        min_length=1, 
        max_length=200,
    )
    description: str | None = None
    completed: bool | None = None
    priority: PriorityEnum | None = None


# ==========================================
# 5. RESPONSE SCHEMA - Dữ liệu trả về
# ==========================================
class TaskResponse(TaskBase):
    """
    Schema cho response - dữ liệu trả về cho client.
    
    📚 model_config:
    - from_attributes = True: cho phép tạo schema từ SQLAlchemy model
      Ví dụ: TaskResponse.model_validate(db_task)
      
    🔄 Flow:
    DB Model (SQLAlchemy) → TaskResponse (Pydantic) → JSON Response
    """
    id: int
    completed: bool
    created_at: datetime | None = None
    updated_at: datetime | None = None
    
    # Cho phép đọc data từ SQLAlchemy model attributes
    model_config = ConfigDict(from_attributes=True)


# ==========================================
# 6. LIST RESPONSE - Response cho danh sách
# ==========================================
class TaskListResponse(BaseModel):
    """Response cho endpoint lấy danh sách tasks."""
    total: int = Field(description="Tổng số tasks")
    tasks: list[TaskResponse] = Field(description="Danh sách tasks")
