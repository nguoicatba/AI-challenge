# Alembic - Database Migrations
# ==============================
# 📚 Alembic quản lý thay đổi schema database theo thời gian.
# 
# Khởi tạo alembic:
#   alembic init alembic
#
# Tạo migration mới:
#   alembic revision --autogenerate -m "add tasks table"
#
# Chạy migration:
#   alembic upgrade head
#
# Rollback:
#   alembic downgrade -1
#
# Xem migration history:
#   alembic history
#
# 📌 Note: Folder này sẽ được tạo khi chạy `alembic init alembic`
# Hiện tại project đang dùng Base.metadata.create_all() trong main.py
# để tự động tạo tables khi startup (phù hợp cho development).
# Trong production, nên dùng Alembic để quản lý migrations.
