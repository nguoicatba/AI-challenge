"""
🚀 Main - Entry point của FastAPI application
=============================================
File này tạo FastAPI app instance, đăng ký routers, middleware, và events.

📚 Kiến thức:
- FastAPI() tạo app instance
- Lifespan: quản lý startup/shutdown events
- include_router(): đăng ký các route modules
- Middleware: xử lý request/response trước/sau khi đến route handler

🔗 Chạy app:
    uvicorn app.main:app --reload --port 8000
    
    Mở browser: http://localhost:8000/docs (Swagger UI)
"""

from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import engine, Base
from app.routers import tasks
from app.middleware import LoggingMiddleware

settings = get_settings()


# ==========================================
# 1. LIFESPAN - STARTUP/SHUTDOWN EVENTS
# ==========================================
@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Quản lý lifecycle của application.
    
    📚 Kiến thức:
    - Code trước `yield` = chạy khi app startup
    - Code sau `yield` = chạy khi app shutdown
    - Thay thế cho @app.on_event("startup") đã deprecated
    """
    # --- STARTUP ---
    print("🚀 Starting up...")
    
    # Tạo tất cả tables trong database (nếu chưa tồn tại)
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created!")
    
    yield  # App đang chạy ở đây...
    
    # --- SHUTDOWN ---
    print("👋 Shutting down...")


# ==========================================
# 2. TẠO FASTAPI APP INSTANCE
# ==========================================
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="""
    📋 **Task Manager API** - Ứng dụng quản lý công việc
    
    ## Tính năng:
    - ✅ Tạo, đọc, cập nhật, xóa tasks (CRUD)
    - 📊 Lọc tasks theo trạng thái
    - 🔍 Tìm kiếm tasks
    
    ## Công nghệ:
    - FastAPI + SQLAlchemy + Pydantic
    """,
    lifespan=lifespan,
    docs_url="/docs",       # Swagger UI
    redoc_url="/redoc",     # ReDoc UI
)


# ==========================================
# 3. ĐĂNG KÝ MIDDLEWARE
# ==========================================
# CORS Middleware - Cho phép frontend gọi API
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],      # Cho phép tất cả HTTP methods
    allow_headers=["*"],      # Cho phép tất cả headers
)

# Custom Logging Middleware
app.add_middleware(LoggingMiddleware)


# ==========================================
# 4. ĐĂNG KÝ ROUTERS
# ==========================================
# Mỗi router là 1 module chứa các endpoints liên quan
app.include_router(
    tasks.router,
    prefix="/api/v1",   # Tất cả routes sẽ có prefix /api/v1
    tags=["Tasks"],     # Nhóm trong Swagger UI
)


# ==========================================
# 5. ROOT ENDPOINT
# ==========================================
@app.get("/", tags=["Root"])
async def root():
    """
    Health check endpoint.
    Dùng để kiểm tra xem API có đang chạy không.
    """
    return {
        "message": f"Welcome to {settings.APP_NAME}!",
        "version": settings.APP_VERSION,
        "docs": "/docs",
    }


@app.get("/health", tags=["Root"])
async def health_check():
    """Kiểm tra sức khỏe của API."""
    return {"status": "healthy"}
