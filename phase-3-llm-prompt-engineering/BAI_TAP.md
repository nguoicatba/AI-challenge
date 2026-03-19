# 📝 Phase 3 — Bài tập chi tiết

> LLM APIs, Prompt Engineering, Function Calling

---

## Bài 1: Prompt Engineering Lab
**Mục tiêu:** Master các kỹ thuật prompting

```python
# === YÊU CẦU ===
# Viết và test prompts cho 5 task types khác nhau:
#
# Task 1: Email Classifier
#   - Input: nội dung email
#   - Output: {"category": "spam|work|personal|newsletter", "confidence": 0.95}
#   - Viết cả zero-shot và few-shot version
#   - So sánh accuracy trên 10 email mẫu
#
# Task 2: Data Extractor
#   - Input: đoạn văn bản mô tả sản phẩm
#   - Output JSON: {"name":"...", "price": 99.9, "features":["..."], "rating": 4.5}
#   - Test với 5 mô tả sản phẩm khác nhau
#
# Task 3: Code Reviewer
#   - Input: đoạn code Python
#   - Output: danh sách issues (severity, line, suggestion)
#   - Dùng Chain-of-Thought
#
# Task 4: Summarizer
#   - Input: bài báo dài
#   - Output: 3-bullet summary
#   - So sánh: direct prompt vs CoT vs step-back
#
# Task 5: SQL Generator
#   - Input: câu hỏi tiếng Việt + schema
#   - Output: SQL query
#   - Test 5 câu hỏi từ đơn giản đến phức tạp

# Lưu kết quả vào file: prompt_benchmark.json
# Với mỗi task ghi: prompt, output, accuracy/quality score
```

---

## Bài 2: LLM Chat App ⭐ (Project chính)
**Mục tiêu:** Streamlit + OpenAI API + streaming

```python
# === YÊU CẦU ===
# Build chat app với Streamlit hoặc Gradio
#
# Features:
# ✅ Chat interface (input + message history)
# ✅ Streaming responses (hiện từng chữ)
# ✅ System prompt configurable (sidebar)
# ✅ Temperature slider (0.0 → 1.0)
# ✅ Model selection dropdown (gpt-4o-mini, gpt-4o)
# ✅ Token counter (hiện số tokens used)
# ✅ Cost estimator (hiện chi phí ước tính)
# ✅ Clear chat button
# ✅ Export conversation to text file
#
# Bonus:
# - Chọn persona (Teacher, Developer, Translator, ...)
# - Image upload (GPT-4o vision)
# - Conversation save/load

# pip install streamlit openai
# streamlit run app.py

# === CẤU TRÚC ===
# llm-chat/
# ├── app.py              # Streamlit app
# ├── llm_client.py       # OpenAI wrapper
# ├── requirements.txt
# └── README.md
```

---

## Bài 3: Structured Data Extractor
**Mục tiêu:** JSON mode, Pydantic + OpenAI

```python
# === YÊU CẦU ===
# Build tool extract thông tin từ text → structured JSON
#
# Use cases:
# 1. Invoice Extractor
#    Input: "Hóa đơn #1234, ngày 15/03/2026, Cty ABC, 
#            3x Laptop Dell $999, 2x Mouse $29, VAT 10%"
#    Output: {
#      "invoice_id": "1234",
#      "date": "2026-03-15",
#      "company": "ABC", 
#      "items": [{"name":"Laptop Dell","qty":3,"price":999}, ...],
#      "subtotal": 3055,
#      "vat": 305.5,
#      "total": 3360.5
#    }
#
# 2. Resume Parser
#    Input: resume text
#    Output: {"name":"...","email":"...","skills":["..."],
#             "experience":[{"company":"...","role":"...","years":2}]}
#
# 3. Meeting Notes Extractor
#    Input: meeting transcript
#    Output: {"attendees":["..."],"topics":["..."],
#             "action_items":[{"task":"...","owner":"...","deadline":"..."}]}
#
# Yêu cầu kỹ thuật:
# - Dùng Pydantic models định nghĩa output schema
# - Dùng OpenAI structured output hoặc JSON mode
# - Xử lý edge cases (missing info, ambiguous data)
# - Test mỗi extractor với 3+ inputs

# === OUTPUT MẪU ===
# === INVOICE EXTRACTION ===
# Input: "Hóa đơn #1234..."
# Status: ✅ Extracted successfully
# {
#   "invoice_id": "1234",
#   "items": [...],
#   "total": 3360.5
# }
```

---

## Bài 4: Function Calling Agent
**Mục tiêu:** OpenAI function calling, tool use

```python
# === YÊU CẦU ===
# Build agent đơn giản có 4 tools:
#
# Tools:
# 1. calculator(expression: str) → float
#    - Tính toán biểu thức: "2 + 3 * 4" → 14
#
# 2. get_weather(city: str) → dict
#    - Giả lập: trả về {"city":"HCM","temp":32,"condition":"Sunny"}
#
# 3. search_web(query: str) → list[str]
#    - Giả lập: trả về 3 fake results
#
# 4. get_current_time(timezone: str) → str
#    - Trả về thời gian hiện tại
#
# Agent loop:
# - User hỏi → LLM quyết định dùng tool nào → Execute → LLM tổng hợp
# - Xử lý multi-tool calls (1 câu hỏi cần nhiều tools)
# - Conversation loop (hỏi nhiều câu liên tiếp)
#
# Test queries:
# "What's 15% of 230?"
# "What's the weather in Hanoi and HCMC?"
# "Search for latest AI news and summarize"
# "What time is it in Tokyo?"

# === OUTPUT MẪU ===
# User: What's 15% of 230?
# 🔧 Calling: calculator("230 * 0.15")
# 📋 Result: 34.5
# Assistant: 15% of 230 is 34.5
#
# User: Compare weather in Hanoi and HCMC
# 🔧 Calling: get_weather("Hanoi")
# 🔧 Calling: get_weather("HCMC")
# 📋 Results: Hanoi 28°C Cloudy, HCMC 32°C Sunny
# Assistant: Hanoi is cooler at 28°C...
```

---

## Bài 5: Multi-model Benchmark
**Mục tiêu:** So sánh LLM models, cost analysis

```python
# === YÊU CẦU ===
# So sánh 2-3 models trên cùng bộ test cases
#
# Models: gpt-4o-mini, gpt-4o (hoặc thêm Claude nếu có API key)
#
# Test cases (10 câu):
# Category 1 - Simple QA (3 câu)
# Category 2 - Reasoning (3 câu)  
# Category 3 - Code generation (2 câu)
# Category 4 - Creative writing (2 câu)
#
# Metrics cho mỗi model:
# - Response quality (tự đánh giá 1-5)
# - Latency (ms)
# - Token count (input + output)
# - Cost ($)
#
# Output: Bảng so sánh + khuyến nghị model nào cho task nào
# Lưu kết quả vào: benchmark_results.json

# === OUTPUT MẪU ===
# === MODEL BENCHMARK ===
# ┌──────────────┬───────────┬──────────┬────────┬─────────┐
# │ Category     │ GPT-4o-m  │ GPT-4o   │ Winner │ Cost $  │
# ├──────────────┼───────────┼──────────┼────────┼─────────┤
# │ Simple QA    │ 4.3/5     │ 4.7/5    │ Tie    │ 10x     │
# │ Reasoning    │ 3.5/5     │ 4.8/5    │ GPT-4o │ 15x     │
# │ Code Gen     │ 3.8/5     │ 4.9/5    │ GPT-4o │ 12x     │
# │ Creative     │ 4.0/5     │ 4.5/5    │ Tie    │ 8x      │
# └──────────────┴───────────┴──────────┴────────┴─────────┘
#
# 💡 Recommendation:
# - Simple tasks → GPT-4o-mini (save 90% cost)
# - Complex reasoning/code → GPT-4o
```

---

## 🏁 Tổng kết Phase 3

| # | Bài tập | Độ khó | Kỹ năng |
|---|---------|--------|---------|
| 1 | Prompt Engineering Lab | ⭐⭐ | Prompting techniques |
| 2 | **LLM Chat App** | ⭐⭐⭐ | Streamlit, streaming |
| 3 | Data Extractor | ⭐⭐⭐ | JSON mode, Pydantic |
| 4 | Function Calling Agent | ⭐⭐⭐ | Tool use, agent loop |
| 5 | Multi-model Benchmark | ⭐⭐ | Cost analysis |

> ✅ **Hoàn thành ≥ 4/5 bài** → Sẵn sàng chuyển sang Phase 4!
