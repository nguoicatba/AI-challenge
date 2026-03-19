"""
🧪 Test Tasks - Unit Tests cho Task API
========================================
Test tất cả CRUD endpoints.

📚 Kiến thức:
- Mỗi test function bắt đầu bằng "test_"
- pytest tự động tìm và chạy các test functions
- assert kiểm tra kết quả

🔗 Chạy tests:
    pytest                      # Chạy tất cả
    pytest -v                   # Verbose mode
    pytest tests/test_tasks.py  # Chạy file cụ thể
    pytest -k "test_create"     # Chạy tests có tên chứa "test_create"
"""


# ==========================================
# 🏠 TEST ROOT ENDPOINTS
# ==========================================
class TestRootEndpoints:
    """Tests cho root endpoints."""
    
    def test_root(self, client):
        """Test GET / trả về welcome message."""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
    
    def test_health_check(self, client):
        """Test GET /health trả về status healthy."""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}


# ==========================================
# ✏️ TEST CREATE TASK
# ==========================================
class TestCreateTask:
    """Tests cho POST /api/v1/tasks."""
    
    def test_create_task_success(self, client):
        """Test tạo task thành công."""
        # Arrange - Chuẩn bị data
        task_data = {
            "title": "Học FastAPI",
            "description": "Học cách tạo REST API",
            "priority": "high",
        }
        
        # Act - Gọi API
        response = client.post("/api/v1/tasks/", json=task_data)
        
        # Assert - Kiểm tra kết quả
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Học FastAPI"
        assert data["description"] == "Học cách tạo REST API"
        assert data["priority"] == "high"
        assert data["completed"] == False
        assert "id" in data
        assert "created_at" in data
    
    def test_create_task_minimal(self, client):
        """Test tạo task chỉ với title (fields khác dùng default)."""
        response = client.post(
            "/api/v1/tasks/",
            json={"title": "Simple task"},
        )
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Simple task"
        assert data["priority"] == "medium"  # Default value
    
    def test_create_task_no_title(self, client):
        """Test tạo task thiếu title → 422 error."""
        response = client.post(
            "/api/v1/tasks/",
            json={"description": "Missing title"},
        )
        assert response.status_code == 422  # Validation error
    
    def test_create_task_empty_title(self, client):
        """Test tạo task với title rỗng → 422 error."""
        response = client.post(
            "/api/v1/tasks/",
            json={"title": ""},
        )
        assert response.status_code == 422


# ==========================================
# 📖 TEST GET TASKS
# ==========================================
class TestGetTasks:
    """Tests cho GET /api/v1/tasks."""
    
    def test_get_tasks_empty(self, client):
        """Test lấy danh sách khi chưa có task nào."""
        response = client.get("/api/v1/tasks/")
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 0
        assert data["tasks"] == []
    
    def test_get_tasks_with_data(self, client):
        """Test lấy danh sách sau khi tạo tasks."""
        # Tạo 3 tasks
        for i in range(3):
            client.post("/api/v1/tasks/", json={"title": f"Task {i}"})
        
        response = client.get("/api/v1/tasks/")
        assert response.status_code == 200
        data = response.json()
        assert data["total"] == 3
        assert len(data["tasks"]) == 3
    
    def test_get_tasks_pagination(self, client):
        """Test pagination với skip và limit."""
        # Tạo 5 tasks
        for i in range(5):
            client.post("/api/v1/tasks/", json={"title": f"Task {i}"})
        
        # Lấy 2 tasks đầu
        response = client.get("/api/v1/tasks/?skip=0&limit=2")
        data = response.json()
        assert len(data["tasks"]) == 2
        assert data["total"] == 5
    
    def test_get_tasks_filter_completed(self, client):
        """Test filter theo completed status."""
        # Tạo 1 task
        resp = client.post("/api/v1/tasks/", json={"title": "Task 1"})
        task_id = resp.json()["id"]
        
        # Đánh dấu completed
        client.put(f"/api/v1/tasks/{task_id}", json={"completed": True})
        
        # Tạo thêm 1 task chưa completed
        client.post("/api/v1/tasks/", json={"title": "Task 2"})
        
        # Filter completed=true
        response = client.get("/api/v1/tasks/?completed=true")
        data = response.json()
        assert data["total"] == 1
        assert data["tasks"][0]["completed"] == True


# ==========================================
# 📖 TEST GET SINGLE TASK
# ==========================================
class TestGetSingleTask:
    """Tests cho GET /api/v1/tasks/{id}."""
    
    def test_get_task_success(self, client):
        """Test lấy task theo id."""
        # Tạo task
        resp = client.post("/api/v1/tasks/", json={"title": "Test Task"})
        task_id = resp.json()["id"]
        
        # Lấy task
        response = client.get(f"/api/v1/tasks/{task_id}")
        assert response.status_code == 200
        assert response.json()["title"] == "Test Task"
    
    def test_get_task_not_found(self, client):
        """Test lấy task không tồn tại → 404."""
        response = client.get("/api/v1/tasks/999")
        assert response.status_code == 404


# ==========================================
# 🔄 TEST UPDATE TASK
# ==========================================
class TestUpdateTask:
    """Tests cho PUT /api/v1/tasks/{id}."""
    
    def test_update_task_title(self, client):
        """Test cập nhật title."""
        # Tạo task
        resp = client.post("/api/v1/tasks/", json={"title": "Old Title"})
        task_id = resp.json()["id"]
        
        # Cập nhật
        response = client.put(
            f"/api/v1/tasks/{task_id}",
            json={"title": "New Title"},
        )
        assert response.status_code == 200
        assert response.json()["title"] == "New Title"
    
    def test_update_task_completed(self, client):
        """Test toggle completed status."""
        resp = client.post("/api/v1/tasks/", json={"title": "Task"})
        task_id = resp.json()["id"]
        
        response = client.put(
            f"/api/v1/tasks/{task_id}",
            json={"completed": True},
        )
        assert response.status_code == 200
        assert response.json()["completed"] == True
    
    def test_update_task_not_found(self, client):
        """Test cập nhật task không tồn tại → 404."""
        response = client.put(
            "/api/v1/tasks/999",
            json={"title": "Nope"},
        )
        assert response.status_code == 404


# ==========================================
# 🗑️ TEST DELETE TASK
# ==========================================
class TestDeleteTask:
    """Tests cho DELETE /api/v1/tasks/{id}."""
    
    def test_delete_task_success(self, client):
        """Test xóa task thành công."""
        resp = client.post("/api/v1/tasks/", json={"title": "To Delete"})
        task_id = resp.json()["id"]
        
        response = client.delete(f"/api/v1/tasks/{task_id}")
        assert response.status_code == 204
        
        # Verify đã xóa
        response = client.get(f"/api/v1/tasks/{task_id}")
        assert response.status_code == 404
    
    def test_delete_task_not_found(self, client):
        """Test xóa task không tồn tại → 404."""
        response = client.delete("/api/v1/tasks/999")
        assert response.status_code == 404
