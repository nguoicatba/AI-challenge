# 📝 Phase 7 — Bài tập chi tiết

> Evaluation, Monitoring, Caching, Cost Optimization

---

## Bài 1: Hallucination Detector
**Mục tiêu:** Build pipeline phát hiện hallucination

```python
# === YÊU CẦU ===
# Build hallucination detection pipeline cho RAG system
#
# 3 detection strategies:
#
# Strategy 1: Claim Verification
#   - Extract từng claim từ answer (dùng LLM)
#   - Kiểm tra mỗi claim có trong context không
#   - Score = số claims supported / tổng claims
#
# Strategy 2: NLI Check
#   - Với mỗi câu trong answer, classify:
#     ENTAILED / NEUTRAL / CONTRADICTED so với context
#   - Score = ratio of ENTAILED sentences
#
# Strategy 3: Self-Consistency
#   - Hỏi LLM cùng câu hỏi 3 lần (temperature=0.7)
#   - Nếu 3 câu trả lời khác nhau → possible hallucination
#   - Score = similarity giữa 3 responses
#
# Aggregate: overall_score = weighted average of 3 strategies
# If overall < 0.7 → FLAG as hallucination
#
# Test: Tạo 10 pairs (answer, context):
#   - 5 faithful answers
#   - 5 hallucinated answers
#   - Detector phải đúng ≥ 8/10

# === OUTPUT MẪU ===
# === HALLUCINATION DETECTION ===
# Test Case 1: "The company was founded in 1999..."
#   Claim Verification:  0.90 ✅
#   NLI Check:           0.85 ✅
#   Self-Consistency:     0.92 ✅
#   Overall:              0.89 → NOT hallucinated
#
# Test Case 6: "Revenue increased 500% in Q1..."
#   Claim Verification:  0.30 ❌
#   NLI Check:           0.25 ❌
#   Self-Consistency:     0.45 ❌
#   Overall:              0.33 → HALLUCINATION DETECTED
#
# Accuracy: 9/10 (90%)
```

---

## Bài 2: Monitoring Dashboard
**Mục tiêu:** Setup monitoring cho LLM app

```python
# === YÊU CẦU ===
# Setup monitoring stack cho RAG/Agent app
#
# Option A: LangFuse (recommended, self-hosted)
#   - docker-compose chạy LangFuse
#   - Instrument RAG pipeline 
#   - Track: latency, tokens, scores per query
#
# Option B: Custom metrics (nếu không dùng LangFuse)
#   - Prometheus metrics endpoint
#   - Grafana dashboard
#
# Metrics cần track:
# 1. Request latency (P50, P95, P99)
# 2. Token usage (input, output, total)
# 3. Cost per request ($)
# 4. Error rate
# 5. Retrieval scores (top-1, top-5)
# 6. User feedback (thumbs up/down)
#
# Dashboard cần có:
# ✅ Real-time latency chart
# ✅ Token usage over time
# ✅ Daily cost chart
# ✅ Error rate alert (> 5%)
# ✅ Top failed queries
#
# Run 100 test queries → screenshot dashboard
```

---

## Bài 3: Caching Layer
**Mục tiêu:** Implement semantic + exact caching

```python
# === YÊU CẦU ===
# Build caching layer cho RAG system
#
# 1. Exact Cache:
#    - Hash(query) → cached response
#    - TTL: 1 giờ
#    - Dùng Python dict (hoặc Redis nếu có)
#
# 2. Semantic Cache:
#    - Embed query → compare với cached queries
#    - Nếu cosine_similarity > 0.95 → cache HIT
#    - Dùng sentence-transformers
#
# 3. Benchmark:
#    - Chạy 100 queries (50 unique + 50 repeat/similar)
#    - Đo: cache hit rate, latency with/without cache, cost savings
#
# 4. Invalidation:
#    - Manual: clear cache cho specific query
#    - TTL: auto-expire sau N giờ
#    - On-update: clear khi document mới được index
#
# Target:
# - Cache hit rate > 40% trên realistic workload
# - Latency improvement > 5x cho cached queries
# - Cost savings > 30%

# === OUTPUT MẪU ===
# === CACHING BENCHMARK (100 queries) ===
# 
# Without cache:
#   Avg latency: 2,100ms
#   Total tokens: 150,000
#   Total cost: $0.45
#
# With cache:
#   Avg latency: 850ms (60% faster)
#   Total tokens: 82,000 (45% less)
#   Total cost: $0.25 (44% savings)
#   Exact hits: 35
#   Semantic hits: 12
#   Misses: 53
#   Hit rate: 47%
```

---

## Bài 4: Cost Optimizer
**Mục tiêu:** Model routing + prompt compression

```python
# === YÊU CẦU ===
# Build cost optimization layer
#
# 1. Model Router:
#    - Classify query complexity: SIMPLE / MEDIUM / COMPLEX
#    - SIMPLE → gpt-4o-mini ($0.15/1M tokens)
#    - COMPLEX → gpt-4o ($2.50/1M tokens)
#    - Benchmark accuracy vs cost
#
# 2. Prompt Compression:
#    - Remove redundant context chunks
#    - Truncate long chunks to key sentences
#    - Measure: quality impact vs token savings
#
# 3. Batch Processing:
#    - Batch similar queries → 1 API call
#    - Useful for evaluation pipelines
#
# Benchmark: 50 queries
#   - All gpt-4o: cost $X, quality Y
#   - With router: cost $Z, quality W
#   - Calculate: cost savings vs quality drop

# === OUTPUT MẪU ===
# === COST OPTIMIZATION ===
# 
# Baseline (all gpt-4o):
#   Cost: $0.82 | Quality: 4.5/5
#
# With model router:
#   Cost: $0.28 | Quality: 4.3/5
#   💰 Savings: 66%, quality drop: 4%
#
# With router + compression:
#   Cost: $0.21 | Quality: 4.2/5
#   💰 Savings: 74%, quality drop: 7%
#
# Routing decisions:
#   SIMPLE:  28 queries → gpt-4o-mini
#   COMPLEX: 22 queries → gpt-4o
```

---

## 🏁 Tổng kết Phase 7

| # | Bài tập | Độ khó | Kỹ năng |
|---|---------|--------|---------|
| 1 | **Hallucination Detector** | ⭐⭐⭐ | LLM evaluation |
| 2 | Monitoring Dashboard | ⭐⭐⭐ | LangFuse, metrics |
| 3 | **Caching Layer** | ⭐⭐⭐ | Semantic cache |
| 4 | Cost Optimizer | ⭐⭐⭐ | Model routing |

> ✅ **Hoàn thành ≥ 3/4 bài** → Sẵn sàng chuyển sang Phase 8!
