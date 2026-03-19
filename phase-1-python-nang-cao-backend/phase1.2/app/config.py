"""
⚙️ Config - Cấu hình ứng dụng
============================
Sử dụng pydantic-settings để quản lý cấu hình từ environment variables và .env file.

📚 Kiến thức:
- BaseSettings tự động đọc từ .env file
- Validator giúp validate config trước khi app chạy
- model_config cho phép tùy chỉnh behavior

🔗 Docs: https://docs.pydantic.dev/latest/concepts/pydantic_settings/
"""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """
    Cấu hình chính của ứng dụng.
    
    Mỗi field sẽ tự động đọc từ:
    1. Environment variable (ưu tiên cao nhất)
    2. File .env
    3. Giá trị default
    """
    
    # --- App Settings ---
    APP_NAME: str = "FastAPI Task Manager"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # --- Database ---
    # SQLite cho đơn giản khi học, sau có thể đổi sang PostgreSQL
    DATABASE_URL: str = "sqlite:///./tasks.db"
    
    # --- Security ---
    SECRET_KEY: str = "your-secret-key-change-in-production"
    
    # --- CORS ---
    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:8000"]
    
    model_config = {
        "env_file": ".env",           # Đọc từ file .env
        "env_file_encoding": "utf-8",
        "case_sensitive": True,        # Phân biệt hoa thường
    }


@lru_cache()
def get_settings() -> Settings:
    """
    Tạo và cache Settings instance.
    
    📚 lru_cache đảm bảo Settings chỉ được tạo 1 lần,
    tránh đọc .env file mỗi lần gọi.
    """
    return Settings()
