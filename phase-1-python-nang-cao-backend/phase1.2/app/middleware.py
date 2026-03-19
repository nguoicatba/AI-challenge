"""
🔧 Middleware - Custom Middleware
=================================
Middleware xử lý request/response TRƯỚC và SAU khi đến route handler.

📚 Kiến thức:
- Middleware chạy cho MỌI request
- Flow: Request → Middleware → Route Handler → Middleware → Response
- Dùng cho: logging, authentication, rate limiting, CORS, etc.

🔗 Docs: https://fastapi.tiangolo.com/tutorial/middleware/

📊 Flow diagram:
    Client Request
         ↓
    [Middleware 1] ← Xử lý request
         ↓
    [Middleware 2]
         ↓
    [Route Handler] ← Xử lý business logic
         ↓
    [Middleware 2] ← Xử lý response
         ↓
    [Middleware 1]
         ↓
    Client Response
"""

import time
import logging
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    """
    Middleware ghi log mỗi request.
    
    📚 BaseHTTPMiddleware:
    - Class-based middleware
    - Override dispatch() method
    - call_next(request) để chuyển tiếp request đến handler tiếp theo
    
    Output example:
    ✅ GET /api/v1/tasks 200 - 15.23ms
    ❌ POST /api/v1/tasks 422 - 5.10ms
    """
    
    async def dispatch(self, request: Request, call_next) -> Response:
        """
        Xử lý mỗi request.
        
        📚 Flow:
        1. Ghi nhận thời gian bắt đầu
        2. Gọi call_next() → chuyển request đến route handler
        3. Ghi nhận thời gian kết thúc
        4. Log kết quả
        """
        # --- TRƯỚC khi xử lý request ---
        start_time = time.time()
        
        # Thông tin request
        method = request.method
        url = str(request.url.path)
        
        # --- Gọi route handler ---
        response = await call_next(request)
        
        # --- SAU khi xử lý xong ---
        process_time = (time.time() - start_time) * 1000  # Convert to ms
        status_code = response.status_code
        
        # Chọn icon theo status code
        icon = "✅" if status_code < 400 else "❌"
        
        # Log kết quả
        logger.info(
            f"{icon} {method} {url} {status_code} - {process_time:.2f}ms"
        )
        
        # Thêm header custom (optional)
        response.headers["X-Process-Time"] = f"{process_time:.2f}ms"
        
        return response
