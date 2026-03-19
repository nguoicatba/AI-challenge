"""
🔗 Dependencies - Shared Dependencies
======================================
Chứa các dependencies dùng chung giữa nhiều routers.

📚 Kiến thức - Dependency Injection (DI):
FastAPI sử dụng Depends() để "injection" dependencies vào route handlers.

Lợi ích:
1. Code reuse: Viết 1 lần, dùng nhiều nơi
2. Testing: Dễ mock/override khi test
3. Separation of Concerns: Tách logic ra khỏi route
4. Composability: Dependencies có thể chứa dependencies khác

🔗 Docs: https://fastapi.tiangolo.com/tutorial/dependencies/
"""

from fastapi import Query


# ==========================================
# 1. PAGINATION DEPENDENCY
# ==========================================
class PaginationParams:
    """
    Dependency cho pagination parameters.
    
    📚 Sử dụng class-based dependency:
    - FastAPI sẽ tạo instance mới cho mỗi request
    - Class attributes trở thành query parameters
    
    Cách dùng:
    ```python
    @router.get("/items")
    def get_items(pagination: PaginationParams = Depends()):
        skip = pagination.skip
        limit = pagination.limit
    ```
    """
    
    def __init__(
        self,
        skip: int = Query(default=0, ge=0, description="Số records bỏ qua"),
        limit: int = Query(default=10, ge=1, le=100, description="Số records mỗi trang"),
    ):
        self.skip = skip
        self.limit = limit


# ==========================================
# 2. COMMON QUERY PARAMETERS
# ==========================================
class CommonQueryParams:
    """
    Common query parameters cho search và filter.
    
    📚 Có thể kết hợp nhiều dependencies:
    ```python
    @router.get("/items")
    def get_items(
        pagination: PaginationParams = Depends(),
        common: CommonQueryParams = Depends(),
    ):
        ...
    ```
    """
    
    def __init__(
        self,
        q: str | None = Query(default=None, description="Từ khóa tìm kiếm"),
        sort_by: str = Query(default="created_at", description="Sắp xếp theo field"),
        order: str = Query(default="desc", pattern="^(asc|desc)$", description="Thứ tự sắp xếp"),
    ):
        self.q = q
        self.sort_by = sort_by
        self.order = order
