# =============================================
# 🐳 Dockerfile - Build image cho FastAPI app
# =============================================
# 📚 Multi-stage build giúp image nhỏ hơn
# 
# Chạy:
#   docker build -t fastapi-task-manager .
#   docker run -p 8000:8000 fastapi-task-manager

# Stage 1: Base image
FROM python:3.12-slim

# Không tạo .pyc files và không buffer output
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Set working directory
WORKDIR /app

# Copy requirements trước (để Docker cache layer)
COPY requirements.txt .

# Cài đặt dependencies
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Expose port
EXPOSE 8000

# Chạy app với uvicorn
# --host 0.0.0.0: lắng nghe trên tất cả interfaces
# --port 8000: port mặc định
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
