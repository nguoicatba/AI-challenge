# Phase 0 — Nền tảng lập trình & Tư duy kỹ sư

> ⏱️ **Thời gian:** 4–6 tuần | 📊 **Độ khó:** ⭐ Beginner

---

## 🎯 Mục tiêu Phase này

Sau khi hoàn thành Phase 0, bạn sẽ:
- ✅ Viết code Python sạch, có cấu trúc, có type hints
- ✅ Hiểu và áp dụng cấu trúc dữ liệu & thuật toán cơ bản
- ✅ Sử dụng Git & command line thành thạo
- ✅ Có mindset của một software engineer (không chỉ viết code chạy được)

---

## 📘 Tuần 1–2: Python Cơ bản

### Ngày 1–3: Cài đặt & Kiến thức nền

#### Cài đặt môi trường
```bash
# 1. Cài Python 3.11+ từ python.org
# 2. Cài VS Code + Extensions:
#    - Python (Microsoft)
#    - Pylance
#    - GitLens
#    - Python Docstring Generator

# 3. Cài Windows Terminal + WSL2 (khuyến khích)
wsl --install

# 4. Kiểm tra
python --version    # Python 3.11.x
pip --version       # pip 23.x
```

#### Variables & Data Types
```python
# Các kiểu dữ liệu cơ bản
name: str = "AI Engineer"          # String
age: int = 25                       # Integer
salary: float = 1500.50            # Float
is_active: bool = True             # Boolean
skills: list = ["Python", "ML"]    # List
info: dict = {"role": "AI"}       # Dictionary
unique_ids: set = {1, 2, 3}       # Set
coordinates: tuple = (10.5, 20.3) # Tuple

# F-strings (cách format chuỗi hiện đại)
print(f"Xin chào {name}, tuổi {age}")

# Type checking
print(type(name))      # <class 'str'>
isinstance(name, str)  # True
```

#### Operators & Control Flow
```python
# So sánh
x = 10
print(x > 5 and x < 20)   # True
print(x == 10 or x == 20)  # True

# If/elif/else
score = 85
if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
else:
    grade = "F"

# Ternary operator
result = "Pass" if score >= 50 else "Fail"

# Match/case (Python 3.10+)
match grade:
    case "A":
        print("Xuất sắc!")
    case "B":
        print("Giỏi!")
    case _:
        print("Cần cố gắng")
```

### Ngày 4–7: Loops, Functions & Collections

#### Loops
```python
# For loop
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Enumerate (lấy index)
for i, fruit in enumerate(fruits):
    print(f"{i}: {fruit}")

# Range
for i in range(5):        # 0, 1, 2, 3, 4
    print(i)
for i in range(2, 10, 2): # 2, 4, 6, 8
    print(i)

# While loop
count = 0
while count < 5:
    print(count)
    count += 1

# List comprehension (⭐ rất quan trọng)
squares = [x**2 for x in range(10)]
evens = [x for x in range(20) if x % 2 == 0]
matrix = [[i*j for j in range(5)] for i in range(5)]

# Dictionary comprehension
word_lengths = {word: len(word) for word in ["hello", "world", "python"]}

# Generator expression (tiết kiệm memory)
sum_squares = sum(x**2 for x in range(1000000))
```

#### Functions
```python
# Basic function với type hints
def greet(name: str, greeting: str = "Xin chào") -> str:
    """Tạo lời chào cho người dùng.
    
    Args:
        name: Tên người dùng
        greeting: Lời chào (mặc định: "Xin chào")
    
    Returns:
        Chuỗi lời chào hoàn chỉnh
    """
    return f"{greeting}, {name}!"

# *args và **kwargs
def flexible_func(*args, **kwargs):
    print(f"Args: {args}")
    print(f"Kwargs: {kwargs}")

flexible_func(1, 2, 3, name="AI", role="Engineer")

# Lambda functions
multiply = lambda x, y: x * y
sorted_data = sorted(fruits, key=lambda x: len(x))

# Higher-order functions
numbers = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, numbers))        # [2, 4, 6, 8, 10]
evens = list(filter(lambda x: x % 2 == 0, numbers))   # [2, 4]

from functools import reduce
total = reduce(lambda a, b: a + b, numbers)            # 15
```

#### Collections nâng cao
```python
# Dictionary operations
user = {"name": "AI", "age": 25, "skills": ["Python"]}
user.get("email", "N/A")          # Không lỗi nếu key không tồn tại
user.setdefault("email", "")      # Set nếu chưa có
user.update({"age": 26, "city": "HCM"})

# Merging dicts (Python 3.9+)
defaults = {"theme": "dark", "lang": "vi"}
overrides = {"lang": "en"}
config = defaults | overrides     # {"theme": "dark", "lang": "en"}

# Collections module
from collections import Counter, defaultdict, deque, namedtuple

# Counter
words = ["apple", "banana", "apple", "cherry", "banana", "apple"]
count = Counter(words)
print(count.most_common(2))  # [('apple', 3), ('banana', 2)]

# defaultdict
grouped = defaultdict(list)
for word in words:
    grouped[word[0]].append(word)  # Group by first letter

# deque (double-ended queue, O(1) append/pop both sides)
dq = deque([1, 2, 3])
dq.appendleft(0)   # deque([0, 1, 2, 3])
dq.rotate(1)        # deque([3, 0, 1, 2])
```

### 📝 Bài tập tuần 1
1. **Calculator CLI** – Máy tính dòng lệnh (+, -, *, /, %, **)
2. **Word Counter** – Đếm từ trong 1 đoạn text, hiện top 10 từ phổ biến
3. **Temperature Converter** – Chuyển đổi °C ↔ °F ↔ K
4. **Password Generator** – Tạo mật khẩu random theo yêu cầu (length, uppercase, digits, symbols)

---

## 📘 Tuần 2: OOP & File I/O

### OOP (Object-Oriented Programming)
```python
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from typing import Optional

# Dataclass (Python 3.7+ — cách viết class hiện đại)
@dataclass
class Task:
    title: str
    description: str
    priority: int = 1
    completed: bool = False
    tags: list[str] = field(default_factory=list)
    
    def complete(self) -> None:
        self.completed = True
    
    def __str__(self) -> str:
        status = "✅" if self.completed else "❌"
        return f"{status} [{self.priority}] {self.title}"


# Abstract Base Class
class Storage(ABC):
    @abstractmethod
    def save(self, data: dict) -> bool:
        pass
    
    @abstractmethod
    def load(self) -> dict:
        pass


# Inheritance
class JSONStorage(Storage):
    def __init__(self, filepath: str):
        self.filepath = filepath
    
    def save(self, data: dict) -> bool:
        import json
        with open(self.filepath, "w") as f:
            json.dump(data, f, indent=2)
        return True
    
    def load(self) -> dict:
        import json
        with open(self.filepath, "r") as f:
            return json.load(f)


# Magic/Dunder methods
class TaskList:
    def __init__(self):
        self._tasks: list[Task] = []
    
    def __len__(self) -> int:
        return len(self._tasks)
    
    def __getitem__(self, index: int) -> Task:
        return self._tasks[index]
    
    def __iter__(self):
        return iter(self._tasks)
    
    def __contains__(self, task: Task) -> bool:
        return task in self._tasks
    
    def add(self, task: Task) -> None:
        self._tasks.append(task)


# Property decorator
class User:
    def __init__(self, name: str, email: str):
        self._name = name
        self._email = email
    
    @property
    def email(self) -> str:
        return self._email
    
    @email.setter
    def email(self, value: str) -> None:
        if "@" not in value:
            raise ValueError("Email không hợp lệ")
        self._email = value
```

### File I/O & Error Handling
```python
import json
import csv
from pathlib import Path

# ⭐ Pathlib (cách hiện đại xử lý file paths)
project_dir = Path("./my_project")
project_dir.mkdir(parents=True, exist_ok=True)

data_file = project_dir / "data" / "users.json"
data_file.parent.mkdir(parents=True, exist_ok=True)

# Đọc/ghi file text
file_path = Path("notes.txt")
file_path.write_text("Hello World", encoding="utf-8")
content = file_path.read_text(encoding="utf-8")

# Context manager (⭐ luôn dùng with)
with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

with open("output.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2, ensure_ascii=False)

# CSV
with open("data.csv", "r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)

# Error Handling
class DataError(Exception):
    """Custom exception cho data errors."""
    pass

def load_config(path: str) -> dict:
    try:
        with open(path, "r") as f:
            config = json.load(f)
        if "api_key" not in config:
            raise DataError("Missing api_key in config")
        return config
    except FileNotFoundError:
        print(f"Config file not found: {path}")
        return {}
    except json.JSONDecodeError as e:
        print(f"Invalid JSON: {e}")
        return {}
    except DataError as e:
        print(f"Data error: {e}")
        raise
    finally:
        print("Config loading attempted")

# Logging (⭐ dùng thay print() trong production)
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger(__name__)

logger.info("Application started")
logger.warning("Low memory warning")
logger.error("Failed to connect to database")
```

### 📝 Bài tập tuần 2
1. **Task Manager CLI** – Ứng dụng quản lý task (add, list, complete, delete) lưu vào JSON file
2. **Contact Book** – Sổ danh bạ với OOP (Contact class, ContactBook class), lưu CSV
3. **File Organizer** – Script tự động sắp xếp files trong 1 folder theo extension
4. **Simple Log Analyzer** – Đọc log file, phân tích patterns, tạo report

---

## 📘 Tuần 3: Cấu trúc dữ liệu & Thuật toán

### Cấu trúc dữ liệu cơ bản
```python
# ===== STACK (LIFO) =====
class Stack:
    def __init__(self):
        self._items: list = []
    
    def push(self, item) -> None:
        self._items.append(item)
    
    def pop(self):
        if self.is_empty():
            raise IndexError("Stack is empty")
        return self._items.pop()
    
    def peek(self):
        return self._items[-1] if self._items else None
    
    def is_empty(self) -> bool:
        return len(self._items) == 0


# ===== QUEUE (FIFO) =====
from collections import deque

class Queue:
    def __init__(self):
        self._items = deque()
    
    def enqueue(self, item) -> None:
        self._items.append(item)
    
    def dequeue(self):
        if self.is_empty():
            raise IndexError("Queue is empty")
        return self._items.popleft()
    
    def is_empty(self) -> bool:
        return len(self._items) == 0


# ===== LINKED LIST =====
class Node:
    def __init__(self, data):
        self.data = data
        self.next: Optional['Node'] = None

class LinkedList:
    def __init__(self):
        self.head: Optional[Node] = None
    
    def append(self, data) -> None:
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
    
    def display(self) -> list:
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        return result


# ===== HASH TABLE (simplified) =====
class HashTable:
    def __init__(self, size: int = 100):
        self._size = size
        self._buckets: list[list] = [[] for _ in range(size)]
    
    def _hash(self, key: str) -> int:
        return hash(key) % self._size
    
    def set(self, key: str, value) -> None:
        index = self._hash(key)
        for i, (k, v) in enumerate(self._buckets[index]):
            if k == key:
                self._buckets[index][i] = (key, value)
                return
        self._buckets[index].append((key, value))
    
    def get(self, key: str):
        index = self._hash(key)
        for k, v in self._buckets[index]:
            if k == key:
                return v
        raise KeyError(key)
```

### Thuật toán quan trọng
```python
# ===== SORTING =====

# Bubble Sort - O(n²) - Dễ hiểu nhất
def bubble_sort(arr: list) -> list:
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Merge Sort - O(n log n) - Chia để trị
def merge_sort(arr: list) -> list:
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left: list, right: list) -> list:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# ===== SEARCHING =====

# Binary Search - O(log n)
def binary_search(arr: list, target: int) -> int:
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

# ===== BIG O NOTATION =====
"""
O(1)       - Constant   - dict lookup, array access
O(log n)   - Logarithmic - binary search
O(n)       - Linear     - loop through array
O(n log n) - Linearithmic - merge sort, timsort
O(n²)      - Quadratic  - nested loops, bubble sort
O(2ⁿ)      - Exponential - recursive fibonacci (naive)
"""
```

### 📝 Bài tập tuần 3
LeetCode problems (giải bằng Python):
1. **Two Sum** (#1) – Hash table
2. **Valid Parentheses** (#20) – Stack
3. **Merge Two Sorted Lists** (#21) – Linked List
4. **Best Time to Buy and Sell Stock** (#121) – Array
5. **Contains Duplicate** (#217) – Set
6. **Valid Anagram** (#242) – Hash table
7. **Binary Search** (#704) – Binary Search
8. **Reverse Linked List** (#206) – Linked List
9. **Maximum Subarray** (#53) – Kadane's algorithm
10. **Climbing Stairs** (#70) – Dynamic Programming

> 🎯 **Mục tiêu:** Giải 5–10 bài/tuần, tập trung hiểu pattern hơn là số lượng

---

## 📘 Tuần 4: Git & Tools

### Git Workflow
```bash
# === SETUP ===
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
git config --global init.defaultBranch main

# === BASIC WORKFLOW ===
git init                        # Khởi tạo repo
git add .                       # Stage all files
git add specific_file.py        # Stage 1 file
git commit -m "feat: add user authentication"  # Commit
git status                      # Xem trạng thái
git log --oneline -10           # Xem 10 commits gần nhất

# === BRANCHING ===
git branch feature/login        # Tạo branch mới
git checkout feature/login      # Chuyển sang branch
git checkout -b feature/login   # Tạo + chuyển (shortcut)
git branch -a                   # Liệt kê tất cả branches

# === REMOTE ===
git remote add origin https://github.com/user/repo.git
git push -u origin main         # Push lần đầu
git push                        # Push các lần sau
git pull                        # Pull thay đổi từ remote
git fetch                       # Fetch mà không merge

# === MERGING ===
git checkout main
git merge feature/login         # Merge branch vào main
git branch -d feature/login     # Xóa branch đã merge

# === STASH (lưu tạm thay đổi) ===
git stash                       # Lưu tạm
git stash list                  # Xem danh sách stash
git stash pop                   # Lấy lại stash gần nhất

# === UNDO ===
git checkout -- file.py         # Undo changes (unstaged)
git reset HEAD file.py          # Unstage file
git reset --soft HEAD~1         # Undo last commit (giữ changes)
git reset --hard HEAD~1         # Undo last commit (mất changes) ⚠️
```

### Commit Message Convention
```
<type>(<scope>): <subject>

Types:
  feat:     Tính năng mới
  fix:      Sửa bug
  docs:     Documentation
  style:    Format code (không ảnh hưởng logic)
  refactor: Refactor code
  test:     Thêm/sửa tests
  chore:    Maintenance tasks

Ví dụ:
  feat(auth): add JWT token authentication
  fix(api): handle null response from external API
  docs(readme): update installation instructions
  refactor(utils): extract validation logic to separate module
```

### Cấu trúc project chuẩn
```
my-project/
├── README.md                # Mô tả project, cách cài đặt, sử dụng
├── .gitignore               # Files không track
├── .env.example             # Template cho environment variables
├── requirements.txt         # Dependencies (hoặc pyproject.toml)
├── setup.py                 # Package setup (nếu cần)
├── src/                     # Source code
│   ├── __init__.py
│   ├── main.py              # Entry point
│   ├── models/              # Data models
│   ├── services/            # Business logic
│   ├── utils/               # Utility functions
│   └── config.py            # Configuration
├── tests/                   # Tests
│   ├── __init__.py
│   ├── test_models.py
│   └── test_services.py
├── docs/                    # Documentation
└── scripts/                 # Helper scripts
```

### Unit Testing với pytest
```python
# tests/test_calculator.py
import pytest
from src.calculator import Calculator

class TestCalculator:
    def setup_method(self):
        self.calc = Calculator()
    
    def test_add(self):
        assert self.calc.add(2, 3) == 5
    
    def test_divide(self):
        assert self.calc.divide(10, 2) == 5.0
    
    def test_divide_by_zero(self):
        with pytest.raises(ZeroDivisionError):
            self.calc.divide(10, 0)
    
    @pytest.mark.parametrize("a, b, expected", [
        (1, 1, 2),
        (-1, 1, 0),
        (0, 0, 0),
        (100, 200, 300),
    ])
    def test_add_parametrize(self, a, b, expected):
        assert self.calc.add(a, b) == expected
```

```bash
# Chạy tests
pytest                          # Chạy tất cả tests
pytest tests/test_calc.py       # Chạy 1 file
pytest -v                       # Verbose output
pytest --cov=src                # Coverage report
```

### 📝 Bài tập tuần 4
1. **Setup GitHub profile** – Tạo account, README profile, SSH keys
2. **CLI Task Manager** (hoàn thiện) – Publish lên GitHub với:
   - README.md đầy đủ (mô tả, screenshots, cách cài đặt)
   - .gitignore
   - Unit tests (pytest, coverage > 80%)
   - Clean commit history
3. **Open Source contribution** – Tìm 1 repo, fix 1 typo hoặc improve docs

---

## 🏁 Checklist hoàn thành Phase 0

### Kiến thức
- [ ] Python variables, data types, operators, control flow
- [ ] Functions, *args, **kwargs, lambda, higher-order functions
- [ ] OOP: class, inheritance, abstract class, property, dunder methods
- [ ] Collections: list, dict, set, tuple, Counter, defaultdict, deque
- [ ] File I/O: text, JSON, CSV, pathlib
- [ ] Error handling: try/except/finally, custom exceptions
- [ ] List/dict comprehension, generators
- [ ] Type hints, dataclasses
- [ ] Stack, Queue, Linked List, Hash Table
- [ ] Sorting (bubble, merge), Binary Search, Big O
- [ ] Git: commit, branch, merge, pull request
- [ ] pytest: unit tests, fixtures, parametrize

### Projects
- [ ] CLI Task Manager (published to GitHub)
- [ ] 50+ LeetCode Easy problems solved
- [ ] GitHub profile với clean repos

### Soft Skills
- [ ] Viết README.md rõ ràng
- [ ] Commit messages theo convention
- [ ] Code có type hints & docstrings

---

## ➡️ Tiếp theo: [Phase 1 — Python nâng cao & Backend](../phase-1-python-nang-cao-backend/README.md)
