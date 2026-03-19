"""
🧠 Task Service - Business Logic Layer
=======================================
Chứa toàn bộ logic nghiệp vụ cho Tasks.

📚 Kiến thức quan trọng - Tại sao tách Service Layer?

🏗️ Kiến trúc 3 tầng (3-Layer Architecture):
    Router (Controller) → Service → Database (Repository)
    
    1. Router: Nhận request, trả response (HTTP concerns)
    2. Service: Xử lý logic nghiệp vụ (Business logic)
    3. Database: Truy vấn dữ liệu (Data access)

✅ Lợi ích:
    - Router không chứa logic → dễ đọc, dễ test
    - Service có thể tái sử dụng ở nhiều nơi
    - Thay đổi DB không ảnh hưởng đến router
    - Unit test dễ dàng hơn (mock DB)
"""

from sqlalchemy.orm import Session
from app.models.task import Task
from app.schemas.task import TaskCreate, TaskUpdate


class TaskService:
    """
    Service class cho Task operations.
    
    📚 Pattern: Service class nhận db session qua constructor
    → Dễ dàng test bằng cách inject mock session
    """
    
    def __init__(self, db: Session):
        """Inject database session."""
        self.db = db
    
    # ==========================================
    # 📖 READ Operations
    # ==========================================
    
    def get_tasks(
        self,
        skip: int = 0,
        limit: int = 10,
        completed: bool | None = None,
    ) -> list[Task]:
        """
        Lấy danh sách tasks với pagination và filter.
        
        📚 SQLAlchemy Query Chain:
        1. query(Task) → SELECT * FROM tasks
        2. filter()    → WHERE clause
        3. offset()    → SKIP n rows (pagination)
        4. limit()     → LIMIT n rows (pagination)
        5. all()       → Execute và trả về list
        """
        query = self.db.query(Task)
        
        # Filter theo completed nếu có
        if completed is not None:
            query = query.filter(Task.completed == completed)
        
        # Sắp xếp theo ngày tạo mới nhất
        query = query.order_by(Task.created_at.desc())
        
        return query.offset(skip).limit(limit).all()
    
    def get_task(self, task_id: int) -> Task | None:
        """
        Lấy 1 task theo id.
        
        📚 .first() trả về:
        - Object nếu tìm thấy
        - None nếu không tìm thấy
        """
        return self.db.query(Task).filter(Task.id == task_id).first()
    
    def count_tasks(self, completed: bool | None = None) -> int:
        """Đếm tổng số tasks (có thể filter)."""
        query = self.db.query(Task)
        if completed is not None:
            query = query.filter(Task.completed == completed)
        return query.count()
    
    # ==========================================
    # ✏️ CREATE Operation
    # ==========================================
    
    def create_task(self, task_data: TaskCreate) -> Task:
        """
        Tạo task mới.
        
        📚 Flow:
        1. Chuyển Pydantic schema → dict
        2. Tạo SQLAlchemy model từ dict
        3. Add vào session (chưa lưu DB)
        4. Commit → lưu vào DB
        5. Refresh → lấy lại data mới nhất từ DB (bao gồm id, timestamps)
        """
        # model_dump() chuyển Pydantic object → dict
        db_task = Task(**task_data.model_dump())
        
        self.db.add(db_task)       # Thêm vào session
        self.db.commit()           # Lưu vào DB
        self.db.refresh(db_task)   # Refresh để lấy id, timestamps
        
        return db_task
    
    # ==========================================
    # 🔄 UPDATE Operation
    # ==========================================
    
    def update_task(self, task_id: int, task_data: TaskUpdate) -> Task | None:
        """
        Cập nhật task.
        
        📚 Partial Update Pattern:
        - exclude_unset=True: chỉ lấy fields mà client thực sự gửi
        - setattr(): set attribute dynamically
        
        Ví dụ: Client gửi {"title": "New Title"}
        → update_data = {"title": "New Title"}
        → Chỉ cập nhật title, giữ nguyên description, completed, etc.
        """
        db_task = self.get_task(task_id)
        if not db_task:
            return None
        
        # Chỉ lấy fields được gửi lên (exclude_unset)
        update_data = task_data.model_dump(exclude_unset=True)
        
        # Cập nhật từng field
        for field, value in update_data.items():
            setattr(db_task, field, value)
        
        self.db.commit()
        self.db.refresh(db_task)
        
        return db_task
    
    # ==========================================
    # 🗑️ DELETE Operation
    # ==========================================
    
    def delete_task(self, task_id: int) -> bool:
        """
        Xóa task.
        
        📚 Return bool để router biết:
        - True: xóa thành công
        - False: không tìm thấy task
        """
        db_task = self.get_task(task_id)
        if not db_task:
            return False
        
        self.db.delete(db_task)
        self.db.commit()
        
        return True
