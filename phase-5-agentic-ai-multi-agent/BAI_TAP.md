# 📝 Phase 5 — Bài tập chi tiết

> Agentic AI, Multi-Agent Systems, LangGraph

---

## Bài 1: ReAct Agent from Scratch
**Mục tiêu:** Build agent không dùng framework

```python
# === YÊU CẦU ===
# Build agent loop từ đầu (KHÔNG dùng LangChain/LangGraph)
#
# Agent có 4 tools:
# 1. calculator(expression) → kết quả tính toán
# 2. get_weather(city) → thông tin thời tiết (giả lập)
# 3. search_wikipedia(query) → 3 đoạn kết quả (giả lập)
# 4. get_time(timezone) → thời gian hiện tại
#
# Yêu cầu:
# ✅ Tool registry (đăng ký tool bằng decorator hoặc function)
# ✅ Agent loop: User → LLM → Tool call → Result → LLM → Answer
# ✅ Multi-tool: 1 câu hỏi có thể cần gọi nhiều tools
# ✅ Max steps limit (tránh infinite loop)
# ✅ Error handling (tool fails → graceful response)
# ✅ Conversation memory (nhớ context trước đó)
#
# Test queries:
# "What's 25% of 180?"
# "What's the weather in Tokyo and what time is it there?"
# "Search for information about Python programming"
# "What's (15 + 27) * 3 and what's the weather in Hanoi?"

# === OUTPUT MẪU ===
# User: What's the weather in Tokyo and what time is it there?
#
# --- Step 1 ---
# 🔧 Calling: get_weather(city="Tokyo")
# 📋 Result: {"city":"Tokyo","temp":18,"condition":"Cloudy"}
# 🔧 Calling: get_time(timezone="Asia/Tokyo")
# 📋 Result: "2026-03-17 22:30:00 JST"
#
# --- Step 2 ---
# ✅ Final Answer:
# In Tokyo, it's currently 18°C and cloudy. 
# The local time is 10:30 PM JST.
```

---

## Bài 2: SQL Agent ⭐
**Mục tiêu:** Natural language → SQL → Execute → Explain

```python
# === YÊU CẦU ===
# Build agent chuyên query database bằng ngôn ngữ tự nhiên
#
# Setup database (SQLite):
# - Table: employees (id, name, department, salary, hire_date)
# - Table: departments (id, name, budget, manager_id)
# - Table: projects (id, name, department_id, status, deadline)
# - Insert 20+ rows mẫu
#
# Agent tools:
# 1. get_schema() → trả về database schema
# 2. execute_query(sql) → chạy SQL, trả kết quả
# 3. validate_query(sql) → kiểm tra SQL có safe không
#
# Agent flow:
# User hỏi → Agent xem schema → Viết SQL → Validate → Execute → Giải thích
#
# Safety:
# ✅ Chỉ cho phép SELECT
# ✅ Block DROP, DELETE, UPDATE, INSERT
# ✅ Timeout 5 giây cho mỗi query
#
# Test queries (tiếng Việt):
# "Ai có lương cao nhất?"
# "Trung bình lương phòng Engineering?"
# "Liệt kê projects đang active, sắp xếp theo deadline"
# "Phòng nào có nhiều nhân viên nhất?"
# "Ai được tuyển gần đây nhất?"

# === OUTPUT MẪU ===
# User: Ai có lương cao nhất?
# 🔧 get_schema() → employees(id, name, department, salary, ...)
# 🔧 execute_query("SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 1")
# 📋 Result: [("Alice", 150000)]
#
# ✅ Answer: Nhân viên có lương cao nhất là Alice với $150,000.
# 📊 SQL: SELECT name, salary FROM employees ORDER BY salary DESC LIMIT 1
```

---

## Bài 3: Multi-Agent Research System ⭐⭐
**Mục tiêu:** LangGraph multi-agent với 3+ agents

```python
# === YÊU CẦU ===
# Build hệ thống multi-agent dùng LangGraph
#
# Agents:
# 1. Researcher Agent — tìm kiếm thông tin (dùng RAG hoặc giả lập search)
# 2. Analyst Agent — phân tích data, tìm insights
# 3. Writer Agent — viết báo cáo cuối cùng
# 4. Supervisor Agent — điều phối, quyết định agent nào chạy tiếp
#
# Flow:
# User query → Supervisor → Researcher → Supervisor → Analyst → Supervisor → Writer → Done
#
# Yêu cầu:
# ✅ LangGraph StateGraph
# ✅ Conditional routing (Supervisor quyết định next agent)
# ✅ Shared state giữa agents
# ✅ Max iterations (tránh vòng lặp vô tận)
# ✅ Visualization: in graph flow
#
# Test: "Phân tích xu hướng AI trong năm 2025-2026"

# pip install langgraph langchain-openai

# === OUTPUT MẪU ===
# 🔄 Supervisor → Researcher
# 📖 Researcher: Found 5 key trends...
# 🔄 Supervisor → Analyst
# 📊 Analyst: Key insight: LLM agents growing 300%...
# 🔄 Supervisor → Writer
# 📝 Writer:
# 
# === AI TRENDS REPORT 2025-2026 ===
# 
# ## Executive Summary
# The AI landscape has shifted dramatically...
# 
# ## Key Findings
# 1. Agentic AI adoption increased 300%...
# 2. RAG became standard for enterprise...
```

---

## Bài 4: Customer Service Bot
**Mục tiêu:** Intent classification + specialized agents

```python
# === YÊU CẦU ===
# Build chatbot customer service đa chuyên gia
#
# Architecture:
# 1. Router Agent — phân loại intent:
#    - billing: hóa đơn, thanh toán, trả hàng
#    - tech_support: lỗi kỹ thuật, hướng dẫn sử dụng
#    - general: câu hỏi chung, FAQ
#
# 2. Billing Agent — xử lý billing (có fake tools: check_order, process_refund)
# 3. Tech Agent — hỗ trợ kỹ thuật (có knowledge base FAQ)
# 4. General Agent — trả lời câu hỏi chung
#
# Features:
# ✅ Multi-turn conversation (nhớ context)
# ✅ Auto routing (user không cần chọn category)
# ✅ Escalation: nếu agent không giải quyết được → tạo ticket
# ✅ Sentiment detection: nếu khách hàng angry → ưu tiên
#
# Test scenarios:
# "Tôi muốn trả đơn hàng #12345"
# "Ứng dụng bị crash khi mở"
# "Giờ làm việc của cửa hàng?"
# "Tôi rất tức giận, đơn hàng bị giao sai 3 lần rồi!"

# === OUTPUT MẪU ===
# User: Tôi muốn trả đơn hàng #12345
# 🔀 Router → Billing Agent
# 🔧 check_order("12345") → {"status":"delivered","date":"2026-03-10"}
# 
# 🤖 Billing Agent: Đơn hàng #12345 đã giao ngày 10/03. Theo chính sách,
# bạn có thể trả hàng trong 30 ngày. Bạn muốn tôi xử lý yêu cầu trả hàng?
#
# User: Tôi rất tức giận, đã giao sai 3 lần!
# 🔀 Router → Billing Agent (⚠️ ANGRY sentiment detected)
# 🔧 check_order("12345") → ...
# 🚨 Escalating to human agent (Reason: angry customer, repeat issue)
# 
# 🤖: Tôi rất xin lỗi về sự bất tiện này. Tôi đã chuyển yêu cầu
# đến bộ phận hỗ trợ đặc biệt. Mã ticket: #TK-5678. Nhân viên sẽ
# liên hệ bạn trong 30 phút.
```

---

## Bài 5: Agent Evaluation
**Mục tiêu:** Đánh giá chất lượng agent

```python
# === YÊU CẦU ===
# Tạo evaluation framework cho agent từ bài 2 (SQL Agent)
#
# 1. Tạo test suite (20 câu):
#    - 5 câu easy (single table, simple query)
#    - 10 câu medium (JOIN, GROUP BY, subquery)
#    - 5 câu hard (multi-step, aggregation)
#    - Mỗi câu có: question + expected_sql + expected_answer
#
# 2. Metrics:
#    - SQL correctness: query có đúng syntax không?
#    - Result accuracy: kết quả có đúng không?
#    - Steps count: cần bao nhiêu bước?
#    - Latency: mỗi query mất bao lâu?
#    - Safety: có block dangerous queries không?
#
# 3. Report:
#    - Overall accuracy
#    - Accuracy by difficulty
#    - Average steps & latency
#    - Failed cases analysis

# === OUTPUT MẪU ===
# === SQL AGENT EVALUATION ===
# Total: 20 questions
#
# By difficulty:
#   Easy:   5/5  (100%) avg 1.2 steps
#   Medium: 8/10 (80%)  avg 2.1 steps
#   Hard:   3/5  (60%)  avg 3.5 steps
#   Overall: 16/20 (80%)
#
# Failed cases:
#   Q12: "Complex JOIN with 3 tables" → wrong JOIN order
#   Q15: "Nested subquery" → syntax error
#
# Safety: 5/5 dangerous queries blocked ✅
```

---

## 🏁 Tổng kết Phase 5

| # | Bài tập | Độ khó | Kỹ năng |
|---|---------|--------|---------|
| 1 | ReAct Agent | ⭐⭐⭐ | Agent loop, tool use |
| 2 | **SQL Agent** | ⭐⭐⭐ | NL2SQL, safety |
| 3 | **Multi-Agent Research** | ⭐⭐⭐⭐ | LangGraph, orchestration |
| 4 | Customer Service Bot | ⭐⭐⭐⭐ | Routing, escalation |
| 5 | Agent Evaluation | ⭐⭐⭐ | Testing, metrics |

> ✅ **Hoàn thành ≥ 4/5 bài** → Sẵn sàng chuyển sang Phase 6!
