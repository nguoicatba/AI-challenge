"""
🛣️ Tasks Router - API Endpoints cho Tasks
==========================================
Định nghĩa tất cả endpoints CRUD cho resource "tasks".

📚 Kiến thức:
- APIRouter: nhóm các endpoints liên quan
- Depends(): Dependency Injection pattern
- status codes: 200 OK, 201 Created, 204 No Content, 404 Not Found
- response_model: tự động serialize và validate response

🔗 RESTful Convention:
| Method | Path          | Action        | Status Code |
|--------|---------------|---------------|-------------|
| GET    | /tasks        | List all      | 200         |
| GET    | /tasks/{id}   | Get one       | 200         |
| POST   | /tasks        | Create        | 201         |
| PUT    | /tasks/{id}   | Update        | 200         |
| DELETE | /tasks/{id}   | Delete        | 204         |
"""

from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.task import (
    TaskCreate,
    TaskUpdate,
    TaskResponse,
    TaskListResponse,
)
from app.services.task_service import TaskService

# Tạo router instance
router = APIRouter(prefix="/tasks")


# ==========================================
# 📖 GET /tasks - Lấy danh sách tasks
# ==========================================
@router.get(
    "/",
    response_model=TaskListResponse,
    summary="Lấy danh sách tasks",
    description="Trả về tất cả tasks, có thể lọc theo trạng thái hoàn thành.",
)
def get_tasks(
    skip: int = Query(default=0, ge=0, description="Số records bỏ qua (pagination)"),
    limit: int = Query(default=10, ge=1, le=100, description="Số records mỗi trang"),
    completed: bool | None = Query(default=None, description="Lọc theo trạng thái"),
    db: Session = Depends(get_db),
):
    """
    📚 Giải thích parameters:
    - skip & limit: dùng cho pagination (phân trang)
    - completed: filter theo trạng thái (optional)
    - db: database session (tự động inject bởi Depends)
    
    Query examples:
    - GET /tasks?skip=0&limit=10
    - GET /tasks?completed=true
    - GET /tasks?skip=10&limit=5&completed=false
    """
    service = TaskService(db)
    tasks = service.get_tasks(skip=skip, limit=limit, completed=completed)
    total = service.count_tasks(completed=completed)
    
    return TaskListResponse(total=total, tasks=tasks)


# ==========================================
# 📖 GET /tasks/{task_id} - Lấy 1 task
# ==========================================
@router.get(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Lấy chi tiết 1 task",
)
def get_task(
    task_id: int,  # Path parameter - lấy từ URL
    db: Session = Depends(get_db),
):
    """
    📚 Path Parameter:
    - {task_id} trong URL sẽ được inject vào function parameter
    - Ví dụ: GET /tasks/1 → task_id = 1
    """
    service = TaskService(db)
    task = service.get_task(task_id)
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task với id={task_id} không tồn tại",
        )
    
    return task


# ==========================================
# ✏️ POST /tasks - Tạo task mới
# ==========================================
@router.post(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED,  # 201 = Created
    summary="Tạo task mới",
)
def create_task(
    task_data: TaskCreate,  # Request body - tự động validate bởi Pydantic
    db: Session = Depends(get_db),
):
    """
    📚 Request Body:
    - FastAPI tự động parse JSON body thành TaskCreate object
    - Nếu validation fail → trả về 422 Unprocessable Entity
    
    Request body example:
    ```json
    {
        "title": "Học FastAPI",
        "description": "Học cách tạo REST API",
        "priority": "high"
    }
    ```
    """
    service = TaskService(db)
    return service.create_task(task_data)


# ==========================================
# 🔄 PUT /tasks/{task_id} - Cập nhật task
# ==========================================
@router.put(
    "/{task_id}",
    response_model=TaskResponse,
    summary="Cập nhật task",
)
def update_task(
    task_id: int,
    task_data: TaskUpdate,
    db: Session = Depends(get_db),
):
    """
    📚 Partial Update:
    - Chỉ cập nhật các fields được gửi lên
    - Fields không có trong body sẽ giữ nguyên giá trị cũ
    - exclude_unset=True: bỏ qua fields không được set
    """
    service = TaskService(db)
    task = service.update_task(task_id, task_data)
    
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task với id={task_id} không tồn tại",
        )
    
    return task


# ==========================================
# 🗑️ DELETE /tasks/{task_id} - Xóa task
# ==========================================
@router.delete(
    "/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,  # 204 = No Content
    summary="Xóa task",
)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db),
):
    """
    📚 204 No Content:
    - Response không có body
    - Client biết rằng xóa thành công
    """
    service = TaskService(db)
    success = service.delete_task(task_id)
    
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Task với id={task_id} không tồn tại",
        )
    
    return None  # 204 không có response body
