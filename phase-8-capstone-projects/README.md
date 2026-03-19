# Phase 8 — Capstone Projects

> ⏱️ **Thời gian:** 4–8 tuần | 📊 **Độ khó:** ⭐⭐⭐⭐⭐ Expert
>
> 🏆 **Portfolio = Vé vào cửa phỏng vấn. Build 2–3 projects aligned với Vinsmart Future products.**

---

## 🎯 Mục tiêu Phase này

- ✅ Build 2–3 production-grade AI projects
- ✅ Deploy ít nhất 1 project lên cloud với monitoring
- ✅ Có demo video & documentation đầy đủ
- ✅ Code sạch, tests, CI/CD pipeline

---

## 🏆 Project 1: Enterprise Search Engine

> *Tương ứng với: Enterprise Search product tại Vinsmart Future*

### Mô tả
Hệ thống tìm kiếm nội bộ doanh nghiệp, cho phép nhân viên tìm kiếm thông tin
across documents (PDF, Word, Confluence) bằng ngôn ngữ tự nhiên.

### Architecture
```
┌──────────────────────────────────────────────────────────┐
│                 ENTERPRISE SEARCH ENGINE                  │
├──────────────────────────────────────────────────────────┤
│                                                           │
│  ┌─────────────┐    ┌──────────────────────────────┐    │
│  │ Ingestion   │    │       Query Pipeline          │    │
│  │ Pipeline    │    │                                │    │
│  │             │    │  User Query                    │    │
│  │ PDF ──┐    │    │     │                          │    │
│  │ DOCX ─┤    │    │     ▼                          │    │
│  │ HTML ─┤    │    │  Query Expansion                │    │
│  │ CSV ──┘    │    │     │                          │    │
│  │     │      │    │     ▼                          │    │
│  │     ▼      │    │  Hybrid Search                 │    │
│  │  Parse +   │    │  (Dense + BM25)                │    │
│  │  Chunk     │    │     │                          │    │
│  │     │      │    │     ▼                          │    │
│  │     ▼      │    │  Reranking                     │    │
│  │  Embed +   │    │  (Cross-encoder)               │    │
│  │  Index     │    │     │                          │    │
│  │     │      │    │     ▼                          │    │
│  │     ▼      │    │  LLM Generate                  │    │
│  │  Qdrant    │◄───│  + Source Citations             │    │
│  │            │    │     │                          │    │
│  └────────────┘    │     ▼                          │    │
│                    │  Response + Highlights          │    │
│                    └──────────────────────────────────┘    │
│                                                           │
│  ┌────────────────────────────────────────────────────┐  │
│  │  FastAPI  │  PostgreSQL  │  Redis  │  LangFuse    │  │
│  └────────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────┘
```

### Cấu trúc project
```
enterprise-search/
├── app/
│   ├── main.py                  # FastAPI app
│   ├── config.py                # Settings
│   ├── routers/
│   │   ├── search.py            # Search endpoints
│   │   ├── documents.py         # Document management
│   │   └── analytics.py         # Search analytics
│   ├── services/
│   │   ├── ingestion.py         # Document ingestion pipeline
│   │   ├── chunking.py          # Chunking strategies
│   │   ├── embedding.py         # Embedding service
│   │   ├── retrieval.py         # Hybrid retrieval
│   │   ├── reranking.py         # Reranking service
│   │   ├── generation.py        # LLM generation
│   │   └── cache.py             # Caching layer
│   ├── models/                  # Database models
│   ├── schemas/                 # Pydantic schemas
│   └── evaluation/
│       ├── eval_pipeline.py     # RAGAS evaluation
│       └── test_cases.json      # Evaluation dataset
├── tests/
├── docker-compose.yml
├── Dockerfile
├── .github/workflows/ci.yml
└── README.md
```

### API Endpoints
```python
# POST /api/v1/documents/upload      – Upload & ingest document
# GET  /api/v1/documents             – List all documents
# DELETE /api/v1/documents/{id}      – Delete document

# POST /api/v1/search                – Search query
# GET  /api/v1/search/suggest        – Auto-suggest queries
# POST /api/v1/search/{id}/feedback  – Submit feedback

# GET  /api/v1/analytics/queries     – Popular queries
# GET  /api/v1/analytics/performance – System metrics
```

### Milestone checklist
- [ ] Document ingestion (PDF, DOCX, HTML → chunks)
- [ ] Embedding + Qdrant indexing
- [ ] Hybrid search (dense + BM25)
- [ ] Cross-encoder reranking
- [ ] LLM answer generation with citations
- [ ] Metadata filtering (date, author, type)
- [ ] Redis caching (semantic + exact)
- [ ] Search analytics dashboard
- [ ] User feedback collection
- [ ] RAGAS evaluation pipeline
- [ ] Docker + docker-compose
- [ ] CI/CD pipeline
- [ ] README + demo video

---

## 🏆 Project 2: Agentic BI Assistant

> *Tương ứng với: Agentic BI product tại Vinsmart Future*

### Mô tả
AI assistant giúp business users query data, tạo báo cáo, visualize insights
bằng ngôn ngữ tự nhiên — không cần biết SQL.

### Architecture
```
┌──────────────────────────────────────────────────────────┐
│                  AGENTIC BI ASSISTANT                     │
├──────────────────────────────────────────────────────────┤
│                                                           │
│   User: "Show me revenue trends for Q1-Q4"               │
│          │                                                │
│          ▼                                                │
│   ┌──────────────┐                                       │
│   │   Router     │── Intent: data_query | report | help  │
│   │   Agent      │                                       │
│   └──────┬───────┘                                       │
│          │                                                │
│   ┌──────▼───────┐                                       │
│   │   Planner    │── Break into steps                    │
│   │   Agent      │── Validate feasibility                │
│   └──────┬───────┘                                       │
│          │                                                │
│   ┌──────▼───────┐     ┌──────────────┐                 │
│   │  SQL Builder │────▶│  SQL Runner   │                 │
│   │  Agent       │     │  (sandboxed)  │                 │
│   └──────────────┘     └──────┬───────┘                 │
│                               │                          │
│   ┌───────────────────────────▼───────┐                 │
│   │   Analysis Agent                   │                 │
│   │   - Interpret results              │                 │
│   │   - Find trends & anomalies        │                 │
│   │   - Calculate statistics           │                 │
│   └──────────────────┬────────────────┘                 │
│                      │                                    │
│   ┌──────────────────▼────────────────┐                 │
│   │   Visualization Agent              │                 │
│   │   - Generate chart configs         │                 │
│   │   - Create tables                  │                 │
│   │   - Format for presentation        │                 │
│   └──────────────────┬────────────────┘                 │
│                      │                                    │
│                      ▼                                    │
│              📊 Final Response                           │
│              (Text + Charts + Tables)                    │
│                                                           │
│   ┌───────────────────────────────────────────────────┐  │
│   │ LangGraph │ FastAPI │ PostgreSQL │ Streamlit/Gradio│  │
│   └───────────────────────────────────────────────────┘  │
└──────────────────────────────────────────────────────────┘
```

### Sample database schema
```sql
-- Dữ liệu demo cho BI
CREATE TABLE sales (
    id SERIAL PRIMARY KEY,
    date DATE NOT NULL,
    product_category VARCHAR(50),
    product_name VARCHAR(100),
    region VARCHAR(50),
    quantity INT,
    unit_price DECIMAL(10,2),
    total_revenue DECIMAL(12,2),
    customer_segment VARCHAR(50)
);

CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    segment VARCHAR(50),
    created_at TIMESTAMP,
    lifetime_value DECIMAL(12,2)
);

CREATE TABLE marketing (
    id SERIAL PRIMARY KEY,
    campaign_name VARCHAR(100),
    channel VARCHAR(50),
    spend DECIMAL(10,2),
    impressions INT,
    clicks INT,
    conversions INT,
    date DATE
);
```

### Milestone checklist
- [ ] LangGraph multi-agent setup (Router + Planner + SQL + Analyst + Visualizer)
- [ ] Natural language → SQL generation (safe, parameterized)
- [ ] SQL execution sandbox (SELECT only)
- [ ] Result analysis & insight generation
- [ ] Chart generation (Plotly/Matplotlib)
- [ ] Conversational follow-up queries
- [ ] Error handling & graceful degradation
- [ ] Query explanation ("Tại sao query này?")
- [ ] Export results (CSV, PDF)
- [ ] Demo database with sample data
- [ ] Streamlit/Gradio frontend
- [ ] Docker deployment
- [ ] Monitoring + evaluation

---

## 🏆 Project 3: Intelligent Customer Service Assistant

> *Tương ứng với: Customer Service Assistant product tại Vinsmart Future*

### Architecture
```
┌──────────────────────────────────────────────────────────┐
│            CUSTOMER SERVICE ASSISTANT                     │
├──────────────────────────────────────────────────────────┤
│                                                           │
│   Customer: "Tôi muốn trả hàng đơn #12345"              │
│          │                                                │
│   ┌──────▼───────┐                                       │
│   │  Supervisor  │── Manage conversation flow            │
│   │  Agent       │── Track state & context               │
│   └──────┬───────┘                                       │
│          │                                                │
│   ┌──────▼───────┐                                       │
│   │  Classifier  │── billing | tech | returns | general  │
│   │  Agent       │── sentiment detection                 │
│   └──────┬───────┘                                       │
│          │ (returns)                                      │
│   ┌──────▼───────┐     ┌──────────────┐                 │
│   │  Knowledge   │────▶│  Action      │                 │
│   │  Agent (RAG) │     │  Agent       │                 │
│   │  FAQ + Docs  │     │  (API calls) │                 │
│   └──────────────┘     └──────┬───────┘                 │
│                               │                          │
│                        ┌──────▼───────┐                 │
│                        │  Escalation  │                 │
│                        │  Agent       │                 │
│                        │  (→ Human)   │                 │
│                        └──────────────┘                 │
│                                                           │
│   Features:                                               │
│   ├── Multi-turn conversation with memory                │
│   ├── Automatic knowledge retrieval (FAQ + docs)         │
│   ├── Action execution (check order, process return)     │
│   ├── Smart escalation (complexity + sentiment)          │
│   ├── Hallucination guardrails                           │
│   ├── Conversation analytics                             │
│   └── Multi-language support (VN + EN)                   │
└──────────────────────────────────────────────────────────┘
```

### Milestone checklist
- [ ] Multi-agent architecture (Supervisor + Classifier + KB + Action + Escalation)
- [ ] RAG pipeline for FAQ & product documentation
- [ ] Intent classification & routing
- [ ] Action execution (mock APIs: check order, process return)
- [ ] Sentiment detection & smart escalation
- [ ] Multi-turn conversation with memory
- [ ] Hallucination guardrails
- [ ] Conversation history & analytics
- [ ] WebSocket real-time chat
- [ ] Docker deployment
- [ ] Monitoring & evaluation pipeline
- [ ] Demo with test scenarios

---

## 📋 Project Checklist chung

### Code Quality
- [ ] Type hints trên tất cả functions
- [ ] Docstrings cho public functions & classes
- [ ] Consistent code style (ruff/black formatter)
- [ ] Error handling đầy đủ
- [ ] Logging thay vì print()

### Testing
- [ ] Unit tests (coverage > 70%)
- [ ] Integration tests cho API endpoints
- [ ] Evaluation tests cho RAG/Agent quality
- [ ] Load testing results documented

### DevOps
- [ ] Dockerfile (multi-stage, non-root)
- [ ] docker-compose.yml
- [ ] CI/CD pipeline (.github/workflows/)
- [ ] Environment variables / secrets management

### Documentation
- [ ] README.md đầy đủ (setup, usage, architecture)
- [ ] API documentation (auto-generated by FastAPI)
- [ ] Architecture diagram
- [ ] Demo video (2–5 phút)
- [ ] Performance benchmarks

### Portfolio Presentation
```
Mỗi project cần:
1. GitHub repo (clean, well-documented)
2. README với screenshots/GIFs
3. Architecture diagram
4. Demo video (Loom/YouTube, 3–5 phút)
5. Live demo link (optional, bonus lớn)
6. Blog post giải thích technical decisions
```

---

## 🎯 Tiêu chí hoàn thành Phase 8

- [ ] **2/3 projects** hoàn thành
- [ ] **1 project** deploy lên cloud với monitoring
- [ ] Có **demo video** cho mỗi project
- [ ] Code coverage **> 70%**
- [ ] RAG Faithfulness **> 0.85**
- [ ] API latency **P95 < 3s**
- [ ] **README + Architecture doc** cho mỗi project

---

## 🎉 HOÀN THÀNH ROADMAP!

Sau khi hoàn thành 8 phases, bạn đã có:

```
✅ Strong Python + production mindset
✅ FastAPI backend + database skills
✅ ML/DL + NLP + Transformer fundamentals
✅ LLM mastery + Prompt engineering
✅ RAG pipeline production-grade
✅ Agentic AI + Multi-agent systems
✅ DevOps: Docker + K8s + CI/CD + Cloud
✅ Monitoring, evaluation, optimization
✅ 2-3 enterprise-grade portfolio projects

🚀 Bạn đã sẵn sàng apply Vinsmart Future (Vingroup)!
```

---

## 📝 Next Steps

1. **Polish portfolio** – Review & improve project READMEs
2. **Update resume** – 1 page, highlight AI + production skills
3. **LinkedIn** – Update profile, connect with Vingroup engineers
4. **Practice interviews** – Xem lại câu hỏi trong roadmap chính
5. **Apply!** – Tự tin submit application 🚀

> **🔥 "Thích xây hệ thống AI thật, chạy production thật" — đó là bạn!**
