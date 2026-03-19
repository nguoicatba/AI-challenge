# 📝 Phase 8 — Bài tập chi tiết (Capstone Projects)

> Chọn 2/3 projects, build production-grade, deploy + demo

---

## 🏆 Project 1: Enterprise Search Engine

### Milestone 1: Ingestion Pipeline (Tuần 1)
```python
# === TASKS ===
# [ ] Setup project structure (FastAPI + Docker)
# [ ] PDF loader (PyMuPDF) — load + extract text
# [ ] DOCX loader (python-docx) — load + extract text  
# [ ] HTML loader (BeautifulSoup) — load + clean + extract
# [ ] Recursive chunking (configurable size + overlap)
# [ ] Metadata extraction (filename, page, date, author)
# [ ] Embedding service (sentence-transformers)
# [ ] Qdrant indexing (create collection, batch upsert)
# [ ] CLI script: python ingest.py --dir ./documents
# [ ] Test: ingest 20+ documents thành công
```

### Milestone 2: Search Pipeline (Tuần 2)
```python
# === TASKS ===
# [ ] Dense search (Qdrant vector search)
# [ ] Sparse search (BM25)
# [ ] Hybrid retriever (alpha parameter)
# [ ] Cross-encoder reranking
# [ ] Query expansion (LLM generate alternatives)
# [ ] LLM answer generation with citations
# [ ] Source highlighting (relevant passages)
# [ ] FastAPI endpoints: POST /search, GET /suggest
# [ ] Metadata filtering (type, date range)
# [ ] Test: 10 queries cho kết quả chính xác
```

### Milestone 3: Production Features (Tuần 3)
```python
# === TASKS ===
# [ ] Redis caching (exact + semantic)
# [ ] User feedback endpoint (thumbs up/down)
# [ ] Search analytics (popular queries, failed queries)
# [ ] Document management (upload, list, delete via API)
# [ ] RAGAS evaluation pipeline (20 test cases)
# [ ] Faithfulness > 0.85, Relevancy > 0.80
# [ ] Rate limiting
# [ ] Error handling & logging
```

### Milestone 4: Deploy & Polish (Tuần 4)
```python
# === TASKS ===
# [ ] Docker multi-stage build
# [ ] docker-compose (api + qdrant + postgres + redis)
# [ ] GitHub Actions CI/CD
# [ ] README.md (setup, usage, architecture diagram)
# [ ] Demo video (3-5 minutes)
# [ ] Performance benchmark: P95 < 3s
# [ ] (Bonus) Simple React/Streamlit frontend
```

---

## 🏆 Project 2: Agentic BI Assistant

### Milestone 1: Database + SQL Agent (Tuần 1)
```python
# === TASKS ===
# [ ] Setup PostgreSQL with sample business data:
#     - sales (5000+ rows): date, product, region, quantity, revenue
#     - customers (500+ rows): name, segment, lifetime_value
#     - marketing (200+ rows): campaign, channel, spend, conversions
# [ ] Seed script: python seed_database.py
# [ ] SQL Agent: natural language → SQL
# [ ] Query validation (SELECT only, timeout)
# [ ] Schema discovery tool
# [ ] Query explanation tool
```

### Milestone 2: Multi-Agent System (Tuần 2)
```python
# === TASKS ===
# [ ] LangGraph StateGraph setup
# [ ] Router Agent (classify: data_query / report / general)
# [ ] Planner Agent (break complex questions into steps)
# [ ] SQL Builder Agent (generate safe SQL)
# [ ] Analysis Agent (interpret results, find insights)
# [ ] Conditional routing (supervisor pattern)
# [ ] Shared state management
# [ ] Error recovery & fallback
```

### Milestone 3: Visualization + UI (Tuần 3)
```python
# === TASKS ===
# [ ] Visualization Agent (generate Plotly chart configs)
# [ ] Chart types: bar, line, pie, scatter
# [ ] Table formatting for data results
# [ ] Streamlit/Gradio frontend
# [ ] Conversational follow-up queries
# [ ] Export results (CSV download)
# [ ] Session management (conversation memory)
```

### Milestone 4: Polish & Deploy (Tuần 4)
```python
# === TASKS ===
# [ ] Docker deployment (api + postgres + redis)
# [ ] LangFuse monitoring integration
# [ ] Agent evaluation suite (20 business questions)
# [ ] Accuracy > 80% on test queries
# [ ] README + architecture diagram
# [ ] Demo video
# [ ] (Bonus) Scheduled reports
```

---

## 🏆 Project 3: Customer Service Assistant

### Milestone 1: Knowledge Base + RAG (Tuần 1)
```python
# === TASKS ===
# [ ] Create FAQ knowledge base (30+ Q&A pairs)
# [ ] Product documentation (5+ fake product pages)
# [ ] RAG pipeline for knowledge retrieval
# [ ] Qdrant index for FAQ + docs
# [ ] Knowledge Agent (answer from KB)
```

### Milestone 2: Multi-Agent Architecture (Tuần 2)
```python
# === TASKS ===
# [ ] Supervisor Agent (manage conversation flow)
# [ ] Classifier Agent (intent: billing/tech/returns/general)
# [ ] Billing Agent + fake tools (check_order, process_refund)
# [ ] Tech Support Agent + KB retrieval
# [ ] Sentiment detection (happy/neutral/angry)
# [ ] Smart escalation logic
```

### Milestone 3: Conversation + UX (Tuần 3)
```python
# === TASKS ===
# [ ] Multi-turn conversation with memory
# [ ] WebSocket real-time chat (FastAPI)
# [ ] Conversation history storage (PostgreSQL)
# [ ] Hallucination guardrails
# [ ] Response quality checks before sending
# [ ] Simple chat frontend (Streamlit/HTML)
```

### Milestone 4: Deploy & Monitor (Tuần 4)
```python
# === TASKS ===
# [ ] Docker deployment
# [ ] Conversation analytics dashboard
# [ ] Resolution rate tracking
# [ ] Customer satisfaction scoring
# [ ] Test scenarios (10 conversations)
# [ ] README + architecture diagram
# [ ] Demo video
```

---

## 📋 Checklist chung cho mỗi project

### Code Quality
```
[ ] Type hints trên 100% public functions
[ ] Docstrings cho classes và public methods
[ ] ruff format (consistent style)
[ ] Meaningful variable names
[ ] No hardcoded values (use config/env)
[ ] Proper error handling (try/except)
[ ] Logging (không dùng print)
```

### Testing
```
[ ] pytest unit tests (≥ 10 tests)
[ ] API integration tests
[ ] RAG/Agent evaluation tests
[ ] Coverage > 70%
[ ] Test data fixtures
```

### DevOps
```
[ ] Dockerfile (multi-stage, optimized)
[ ] docker-compose.yml
[ ] .env.example
[ ] .gitignore
[ ] GitHub Actions CI
[ ] Health check endpoint
```

### Documentation
```
[ ] README.md
    [ ] Project description
    [ ] Architecture diagram
    [ ] Tech stack
    [ ] Setup instructions
    [ ] Usage examples
    [ ] API documentation link
    [ ] Screenshots/GIFs
[ ] API docs (auto-generated /docs)
[ ] Demo video (3–5 minutes)
```

### Portfolio Presentation
```
[ ] Clean GitHub repo (no junk files, good commit history)
[ ] Professional README with visuals
[ ] Demo video uploaded (YouTube/Loom)
[ ] (Bonus) Live demo URL
[ ] (Bonus) Blog post about technical decisions
```

---

## 🎯 Tiêu chí đạt Phase 8

- [ ] **2/3 projects** code hoàn chỉnh
- [ ] **1 project** deployed với Docker
- [ ] Mỗi project có **demo video**
- [ ] Test coverage **> 70%**
- [ ] RAG Faithfulness **> 0.85**
- [ ] API P95 latency **< 3s**
- [ ] Clean code, proper docs

---

> 🎉 **Hoàn thành Phase 8 = Sẵn sàng apply Vinsmart Future!**
