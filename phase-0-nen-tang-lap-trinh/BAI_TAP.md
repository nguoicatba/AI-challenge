# 📝 Phase 0 — Bài tập chi tiết

> Mỗi bài tập có: mô tả, yêu cầu, gợi ý, và output mẫu.
> Hoàn thành tất cả bài tập trước khi chuyển sang Phase 1.

---

## 🟢 Tuần 1: Python cơ bản

### Bài 1: Hello World nâng cao
**Mục tiêu:** Làm quen print, variables, f-string, type()

```python
# === YÊU CẦU ===
# 1. Tạo các biến sau:
#    - name (str): tên của bạn
#    - age (int): tuổi
#    - height (float): chiều cao (m)
#    - is_student (bool): có phải sinh viên không
#    - skills (list): danh sách 3 kỹ năng
#    - profile (dict): {"email": "...", "city": "..."}
#
# 2. In ra màn hình:
#    "Xin chào, tôi là [name], [age] tuổi, cao [height]m"
#    "Kỹ năng: Python, ML, DL"
#    "Email: xxx@gmail.com, Thành phố: HCM"
#    In kiểu dữ liệu của từng biến

# === OUTPUT MẪU ===
# Xin chào, tôi là Minh, 25 tuổi, cao 1.72m
# Sinh viên: True
# Kỹ năng: Python, ML, DL
# Email: minh@gmail.com, Thành phố: HCM
# name -> <class 'str'>
# age -> <class 'int'>
# ...
```

---

### Bài 2: Máy tính BMI
**Mục tiêu:** Input, tính toán, if/elif/else

```python
# === YÊU CẦU ===
# 1. Nhập chiều cao (m) và cân nặng (kg) từ bàn phím
# 2. Tính BMI = cân nặng / (chiều cao ** 2)
# 3. Phân loại:
#    - BMI < 18.5:  "Thiếu cân"
#    - 18.5 ≤ BMI < 25: "Bình thường"
#    - 25 ≤ BMI < 30: "Thừa cân"
#    - BMI ≥ 30: "Béo phì"
# 4. In kết quả với 2 số thập phân

# === GỢI Ý ===
# - Dùng float(input("...")) để nhập số thực
# - Dùng f-string format: f"{bmi:.2f}"

# === OUTPUT MẪU ===
# Nhập chiều cao (m): 1.72
# Nhập cân nặng (kg): 68
# BMI của bạn: 22.99
# Phân loại: Bình thường
```

---

### Bài 3: Password Generator
**Mục tiêu:** random, string, functions

```python
# === YÊU CẦU ===
# Viết function generate_password() nhận các tham số:
#   - length (int): độ dài mật khẩu (mặc định 12)
#   - use_uppercase (bool): có chữ hoa không (mặc định True)
#   - use_digits (bool): có số không (mặc định True)  
#   - use_symbols (bool): có ký tự đặc biệt không (mặc định True)
#
# Trả về: chuỗi mật khẩu ngẫu nhiên
#
# Thêm function check_strength(password) đánh giá độ mạnh:
#   - "Yếu": chỉ có chữ thường
#   - "Trung bình": có chữ hoa + số
#   - "Mạnh": có chữ hoa + số + ký tự đặc biệt + length >= 12

# === GỢI Ý ===
import random
import string
# string.ascii_lowercase = 'abcdefghijklmnopqrstuvwxyz'
# string.ascii_uppercase = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
# string.digits = '0123456789'
# string.punctuation = '!"#$%&...'

# === OUTPUT MẪU ===
# Mật khẩu: aB3$kL9#mNpQ
# Độ mạnh: Mạnh
# Mật khẩu: abcdefgh
# Độ mạnh: Yếu
```

---

### Bài 4: Word Counter
**Mục tiêu:** String methods, dictionary, sorting

```python
# === YÊU CẦU ===
# 1. Nhận vào 1 đoạn text (có thể hardcode hoặc input)
# 2. Đếm:
#    - Tổng số từ
#    - Tổng số câu (kết thúc bằng . ! ?)
#    - Tổng số ký tự (không tính khoảng trắng)
#    - Từ dài nhất
# 3. Đếm tần suất mỗi từ (không phân biệt hoa/thường)
# 4. Hiển thị TOP 5 từ xuất hiện nhiều nhất
#
# Bonus: Loại bỏ stop words ("the", "is", "a", "an", "and", "or", "in", "on", "at")

# === TEXT MẪU ===
text = """
Python is a popular programming language. Python is used for web development, 
data science, and artificial intelligence. Python is easy to learn and Python 
has a large community. The community creates many useful libraries and tools.
"""

# === OUTPUT MẪU ===
# === THỐNG KÊ VĂN BẢN ===
# Tổng số từ: 35
# Tổng số câu: 4
# Tổng số ký tự: 205
# Từ dài nhất: "intelligence" (12 ký tự)
#
# === TOP 5 TỪ PHỔ BIẾN ===
# 1. python     - 4 lần
# 2. is         - 3 lần
# 3. and        - 2 lần
# 4. community  - 2 lần
# 5. for        - 1 lần
```

---

### Bài 5: Temperature Converter
**Mục tiêu:** Functions, match/case, while loop, input validation

```python
# === YÊU CẦU ===
# 1. Tạo 3 hàm chuyển đổi nhiệt độ:
#    - celsius_to_fahrenheit(c) → F = C × 9/5 + 32
#    - fahrenheit_to_celsius(f) → C = (F - 32) × 5/9
#    - celsius_to_kelvin(c) → K = C + 273.15
#
# 2. Tạo menu lặp (while True):
#    1. Celsius → Fahrenheit
#    2. Fahrenheit → Celsius  
#    3. Celsius → Kelvin
#    4. Thoát
#
# 3. Xử lý lỗi: nếu nhập không phải số → in "Giá trị không hợp lệ"

# === OUTPUT MẪU ===
# === CHUYỂN ĐỔI NHIỆT ĐỘ ===
# 1. Celsius → Fahrenheit
# 2. Fahrenheit → Celsius
# 3. Celsius → Kelvin
# 4. Thoát
# Chọn: 1
# Nhập nhiệt độ (°C): 100
# 100.00°C = 212.00°F
#
# Chọn: 4
# Tạm biệt! 👋
```

---

## 🟢 Tuần 2: OOP & File I/O

### Bài 6: Task Manager CLI ⭐ (Project chính)
**Mục tiêu:** OOP, File I/O, JSON, menu-driven app

```python
# === YÊU CẦU ===
# Xây dựng ứng dụng quản lý công việc (Task Manager) qua dòng lệnh
#
# Classes cần tạo:
# 1. Task (dataclass):
#    - id: int
#    - title: str
#    - description: str (optional)
#    - priority: str ("low", "medium", "high")
#    - completed: bool
#    - created_at: str (datetime)
#
# 2. TaskManager:
#    - add_task(title, description, priority) → Task
#    - list_tasks(filter_completed=None) → list[Task]
#    - complete_task(task_id) → bool
#    - delete_task(task_id) → bool
#    - search_tasks(keyword) → list[Task]
#    - save_to_file(filepath) → None  (lưu JSON)
#    - load_from_file(filepath) → None (đọc JSON)
#
# Menu:
# 1. Thêm task
# 2. Xem tất cả tasks
# 3. Xem tasks chưa hoàn thành
# 4. Hoàn thành task (nhập ID)
# 5. Xóa task (nhập ID)
# 6. Tìm kiếm task
# 7. Thoát (tự động lưu)
#
# Data được lưu vào file tasks.json, tự động load khi khởi động

# === GỢI Ý ===
from dataclasses import dataclass, field, asdict
from datetime import datetime
import json

# === OUTPUT MẪU ===
# === TASK MANAGER ===
# 1. Thêm task
# 2. Xem tất cả tasks
# ...
# Chọn: 1
# Tiêu đề: Học Python OOP
# Mô tả: Hoàn thành bài tập Phase 0
# Ưu tiên (low/medium/high): high
# ✅ Đã thêm task #1: "Học Python OOP"
#
# Chọn: 2
# === DANH SÁCH TASKS ===
# ❌ [#1] [HIGH] Học Python OOP
#    Mô tả: Hoàn thành bài tập Phase 0
#    Tạo lúc: 2026-03-17 20:00:00
```

---

### Bài 7: Contact Book
**Mục tiêu:** OOP, CSV file, search & filter

```python
# === YÊU CẦU ===
# Xây dựng sổ danh bạ lưu trữ thông tin liên lạc
#
# Class Contact:
#   - name: str
#   - phone: str
#   - email: str
#   - group: str ("family", "friend", "work", "other")
#
# Class ContactBook:
#   - add_contact(...)
#   - remove_contact(name)
#   - search(keyword) → tìm theo name hoặc phone
#   - list_by_group(group) → lọc theo nhóm
#   - export_csv(filepath) → xuất ra CSV
#   - import_csv(filepath) → nhập từ CSV
#
# Validation:
#   - Phone phải có 10-11 số
#   - Email phải chứa "@" và "."
#   - Tên không được trống

# === OUTPUT MẪU ===
# ✅ Đã thêm: Nguyễn Văn A (Work)
# ❌ Lỗi: Số điện thoại không hợp lệ "abc123"
# 
# === TÌM KIẾM: "Nguyễn" ===
# 1. Nguyễn Văn A | 0901234567 | a@email.com | Work
# 2. Nguyễn Thị B | 0912345678 | b@email.com | Family
```

---

### Bài 8: File Organizer
**Mục tiêu:** os/pathlib, file operations, dictionary

```python
# === YÊU CẦU ===
# Viết script tự động sắp xếp files trong 1 folder theo phần mở rộng
#
# Cấu trúc output:
# organized/
# ├── Images/        (.jpg, .png, .gif, .svg)
# ├── Documents/     (.pdf, .docx, .txt, .xlsx)
# ├── Videos/        (.mp4, .avi, .mkv)
# ├── Audio/         (.mp3, .wav, .flac)
# ├── Code/          (.py, .js, .html, .css)
# ├── Archives/      (.zip, .rar, .7z)
# └── Others/        (các file khác)
#
# Tính năng:
# 1. Nhận đường dẫn folder từ command line argument
# 2. Tạo các subfolder tự động
# 3. Di chuyển (hoặc copy) files vào đúng folder
# 4. In báo cáo: bao nhiêu files mỗi loại
# 5. Xử lý trùng tên (thêm _1, _2, ...)
#
# Dùng thư viện: pathlib, shutil

# === OUTPUT MẪU ===
# 📁 Đang tổ chức: D:\Downloads
# ✅ report.pdf → Documents/
# ✅ photo.jpg → Images/  
# ✅ song.mp3 → Audio/
# ⚠️ photo.jpg đã tồn tại → lưu thành photo_1.jpg
#
# === BÁO CÁO ===
# Images:    5 files
# Documents: 3 files
# Code:      2 files
# Others:    1 file
# Tổng:      11 files đã sắp xếp
```

---

### Bài 9: Log Analyzer
**Mục tiêu:** File reading, regex, data analysis

```python
# === YÊU CẦU ===
# Phân tích file log và tạo báo cáo
#
# Tạo file log mẫu (sample.log) với format:
# 2026-03-17 10:00:01 [INFO] User login: user1
# 2026-03-17 10:00:05 [ERROR] Database connection failed
# 2026-03-17 10:00:10 [WARNING] High memory usage: 85%
# 2026-03-17 10:01:00 [INFO] API request: /api/users GET 200
# 2026-03-17 10:01:05 [ERROR] API request: /api/data POST 500
#
# Phân tích:
# 1. Đếm số lượng mỗi log level (INFO, ERROR, WARNING)
# 2. Tìm tất cả ERROR entries
# 3. Thống kê API requests: endpoint, method, status code
# 4. Tìm time range (first log → last log)
# 5. Xuất báo cáo ra file report.txt
#
# Bonus: Dùng regex (re module) để parse log entries

# === OUTPUT MẪU ===
# === LOG ANALYSIS REPORT ===
# Period: 2026-03-17 10:00:01 → 2026-03-17 10:30:45
# Total entries: 150
#
# Log Levels:
#   INFO:    120 (80.0%)
#   ERROR:   15  (10.0%)
#   WARNING: 15  (10.0%)
#
# Errors:
#   1. [10:00:05] Database connection failed
#   2. [10:01:05] API request: /api/data POST 500
#
# API Statistics:
#   /api/users  GET  - 50 requests (98% success)
#   /api/data   POST - 20 requests (85% success)
```

---

## 🟢 Tuần 3: Cấu trúc dữ liệu & Thuật toán

### Bài 10: Implement Stack & Queue
```python
# === YÊU CẦU ===
# 1. Implement class Stack với methods:
#    - push(item), pop(), peek(), is_empty(), size()
#    - __str__() để in stack đẹp
#
# 2. Implement class Queue với methods:
#    - enqueue(item), dequeue(), front(), is_empty(), size()
#
# 3. Ứng dụng Stack: kiểm tra dấu ngoặc hợp lệ
#    - Input: "{[()]}"  → True
#    - Input: "{[(])}"  → False
#    - Input: "((("     → False
#
# 4. Ứng dụng Queue: mô phỏng hàng đợi ngân hàng
#    - Khách đến (enqueue) với tên và loại giao dịch
#    - Phục vụ khách (dequeue)
#    - Hiển thị hàng đợi hiện tại
```

---

### Bài 11: LeetCode Tracker
```python
# === YÊU CẦU ===
# Giải 10 bài LeetCode sau và ghi lại solution vào file:
#
# Easy:
# 1. Two Sum (#1)
# 2. Valid Parentheses (#20) — dùng Stack từ bài 10
# 3. Merge Two Sorted Lists (#21)
# 4. Best Time to Buy and Sell Stock (#121)
# 5. Contains Duplicate (#217)
# 6. Valid Anagram (#242)
# 7. Binary Search (#704)
#
# Medium (thử sức):
# 8. Reverse Linked List (#206)
# 9. Maximum Subarray (#53)
# 10. Climbing Stairs (#70)
#
# Với mỗi bài ghi lại:
# - Tên bài & link
# - Cách giải (approach)
# - Time & Space complexity
# - Code solution
# - Bài học rút ra

# Tạo file: leetcode_solutions.py
```

---

### Bài 12: Sorting Visualizer (Console)
```python
# === YÊU CẦU ===
# Implement 3 thuật toán sort và so sánh performance:
#
# 1. Bubble Sort
# 2. Selection Sort  
# 3. Merge Sort
#
# Với mỗi thuật toán:
# - Implement function
# - Đếm số lần so sánh và số lần swap
# - Đo thời gian chạy
#
# Test với arrays kích thước: 100, 1000, 10000
# In bảng so sánh performance

# === OUTPUT MẪU ===
# === SORTING BENCHMARK ===
# Array size: 1000
# ┌─────────────────┬────────────┬───────────┬──────────┐
# │ Algorithm       │ Time (ms)  │ Compares  │ Swaps    │
# ├─────────────────┼────────────┼───────────┼──────────┤
# │ Bubble Sort     │ 45.23      │ 499,500   │ 251,234  │
# │ Selection Sort  │ 32.10      │ 499,500   │ 999      │
# │ Merge Sort      │ 2.15       │ 8,692     │ 0        │
# └─────────────────┴────────────┴───────────┴──────────┘
```

---

## 🟢 Tuần 4: Git & Testing

### Bài 13: Calculator với Unit Tests
```python
# === YÊU CẦU ===
# 1. Tạo class Calculator với methods:
#    - add(a, b), subtract(a, b)
#    - multiply(a, b), divide(a, b)
#    - power(base, exp), sqrt(n)
#    - history() → list các phép tính đã thực hiện
#
# 2. Viết unit tests (pytest) cho TẤT CẢ methods:
#    - Test normal cases
#    - Test edge cases (chia cho 0, sqrt số âm)
#    - Test với nhiều kiểu input (int, float, negative)
#    - Dùng @pytest.mark.parametrize cho ≥ 2 tests
#
# 3. Chạy: pytest tests/ -v --cov=src
#    Target: coverage > 90%

# === CẤU TRÚC PROJECT ===
# calculator/
# ├── src/
# │   ├── __init__.py
# │   └── calculator.py
# ├── tests/
# │   ├── __init__.py
# │   └── test_calculator.py
# ├── requirements.txt      (pytest, pytest-cov)
# └── README.md
```

---

### Bài 14: Git Practice ⭐
```bash
# === YÊU CẦU ===
# 1. Tạo GitHub repo cho Task Manager project (bài 6)
#
# 2. Commit history phải có ÍT NHẤT 10 commits:
#    - feat: add Task dataclass
#    - feat: add TaskManager basic operations
#    - feat: add JSON save/load
#    - feat: add search functionality
#    - feat: add CLI menu
#    - test: add unit tests for Task
#    - test: add unit tests for TaskManager
#    - docs: add README with usage instructions
#    - fix: handle empty task list
#    - refactor: extract validation logic
#
# 3. Tạo branch "feature/export-csv" và merge vào main
#
# 4. README.md phải có:
#    - Mô tả project
#    - Cách cài đặt
#    - Cách sử dụng (với screenshots/examples)
#    - Cấu trúc project
```

---

## 🏁 Tổng kết Phase 0

| # | Bài tập | Độ khó | Kỹ năng | Trạng thái |
|---|---------|--------|---------|------------|
| 1 | Hello World nâng cao | ⭐ | Variables, types | [ ] |
| 2 | Máy tính BMI | ⭐ | Input, if/else | [ ] |
| 3 | Password Generator | ⭐⭐ | Functions, random | [ ] |
| 4 | Word Counter | ⭐⭐ | String, dict | [ ] |
| 5 | Temperature Converter | ⭐⭐ | Functions, loop | [ ] |
| 6 | **Task Manager CLI** | ⭐⭐⭐ | OOP, JSON, menu | [ ] |
| 7 | Contact Book | ⭐⭐⭐ | OOP, CSV | [ ] |
| 8 | File Organizer | ⭐⭐ | pathlib, shutil | [ ] |
| 9 | Log Analyzer | ⭐⭐⭐ | File, regex | [ ] |
| 10 | Stack & Queue | ⭐⭐ | Data structures | [ ] |
| 11 | LeetCode 10 bài | ⭐⭐ | Algorithms | [ ] |
| 12 | Sorting Benchmark | ⭐⭐ | Algorithms | [ ] |
| 13 | Calculator + Tests | ⭐⭐ | pytest, TDD | [ ] |
| 14 | Git Practice | ⭐⭐ | Git, GitHub | [ ] |

> ✅ **Hoàn thành ≥ 10/14 bài** → Sẵn sàng chuyển sang Phase 1!
