# 📝 Phase 4 — Bài tập chi tiết

> RAG Pipeline, Vector Database, Retrieval Optimization

---

## Bài 1: Basic RAG — PDF Q&A ⭐
**Mục tiêu:** Build RAG pipeline đầu tiên

```python
# === YÊU CẦU ===
# Build chatbot Q&A trả lời câu hỏi từ file PDF
#
# Steps:
# 1. Load PDF (dùng PyMuPDF hoặc pdfplumber)
#    - Test với 1 PDF document (handbook, report, ...)
#    - Tạo 1 file PDF mẫu nếu chưa có
#
# 2. Chunking:
#    - Recursive character splitting
#    - Chunk size: 500, overlap: 50
#    - In ra số chunks tạo được
#
# 3. Embedding:
#    - Dùng sentence-transformers "all-MiniLM-L6-v2" (free, local)
#
# 4. Vector Store:
#    - ChromaDB (đơn giản nhất)
#    - Index tất cả chunks
#
# 5. Query:
#    - Nhận câu hỏi từ user
#    - Search top-5 chunks relevant nhất
#    - Gửi context + question cho LLM (OpenAI)
#    - In answer + sources
#
# 6. Loop: cho user hỏi nhiều câu liên tiếp

# pip install chromadb sentence-transformers pymupdf openai

# === CẤU TRÚC ===
# basic-rag/
# ├── app.py           # Main script
# ├── ingest.py        # Load + chunk + embed + index
# ├── query.py         # Search + generate
# ├── data/            # PDF files
# ├── chroma_db/       # Vector storage
# └── requirements.txt

# === OUTPUT MẪU ===
# 📄 Loaded: company_handbook.pdf (45 pages)
# 📦 Created 128 chunks (avg 450 chars)
# ✅ Indexed 128 chunks to ChromaDB
#
# 🤖 Hỏi (hoặc 'quit' để thoát): What is the leave policy?
#
# 📝 Answer:
# Employees are entitled to 15 days of annual leave...
#
# 📚 Sources:
# 1. [Page 12] "Annual leave policy states that..."  (score: 0.89)
# 2. [Page 13] "Special leave may be granted..."      (score: 0.82)
```

---

## Bài 2: Advanced RAG — Hybrid Search + Reranking
**Mục tiêu:** Nâng cấp RAG với hybrid search và reranking

```python
# === YÊU CẦU ===
# Nâng cấp bài 1 với các tính năng nâng cao:
#
# 1. Hybrid Search:
#    - Dense search (vector similarity) + Sparse search (BM25)
#    - Implement class HybridRetriever
#    - Parameter alpha (0-1) điều chỉnh tỷ lệ dense/sparse
#
# 2. Reranking:
#    - Dùng cross-encoder "cross-encoder/ms-marco-MiniLM-L-6-v2"
#    - Retrieve 20 → Rerank → Top 5
#
# 3. Query Expansion:
#    - Dùng LLM tạo 3 biến thể của query
#    - Search với tất cả queries, merge kết quả
#
# 4. So sánh kết quả:
#    - Tạo 10 câu hỏi test + ground truth answers
#    - Đo: basic RAG vs hybrid vs hybrid+rerank vs hybrid+rerank+expansion
#    - In bảng so sánh

# pip install rank_bm25 sentence-transformers

# === OUTPUT MẪU ===
# === RAG COMPARISON (10 questions) ===
# ┌────────────────────────────┬───────────┬───────────┐
# │ Method                     │ Hit@5     │ Avg Score │
# ├────────────────────────────┼───────────┼───────────┤
# │ Basic (dense only)         │ 60%       │ 0.72      │
# │ Hybrid (dense + BM25)      │ 80%       │ 0.81      │
# │ Hybrid + Rerank            │ 90%       │ 0.88      │
# │ Hybrid + Rerank + Expand   │ 90%       │ 0.91      │
# └────────────────────────────┴───────────┴───────────┘
```

---

## Bài 3: Vector DB Comparison
**Mục tiêu:** Hands-on với 2+ vector databases

```python
# === YÊU CẦU ===
# Implement cùng 1 use case trên 2 vector databases, so sánh
#
# Databases: ChromaDB + Qdrant (hoặc Weaviate)
#
# Tasks cho mỗi DB: 
# 1. Create collection/index
# 2. Insert 1000 documents (có metadata)
# 3. Search top-10 (vector search)
# 4. Search with metadata filter
# 5. Update documents
# 6. Delete documents
#
# Benchmark:
# - Insert time (1000 docs)
# - Search latency (100 queries)
# - Search with filter latency
# - Memory usage
# - Code complexity (lines of code)
#
# Viết wrapper class chung cho cả 2:
# class VectorStore(ABC):
#     def insert(docs): ...
#     def search(query, top_k, filters): ...
#     def delete(ids): ...

# === OUTPUT MẪU ===
# === VECTOR DB BENCHMARK ===
# ┌──────────────┬───────────┬──────────┬───────────┐
# │ Metric       │ ChromaDB  │ Qdrant   │ Winner    │
# ├──────────────┼───────────┼──────────┼───────────┤
# │ Insert 1K    │ 1.2s      │ 0.8s     │ Qdrant    │
# │ Search P50   │ 15ms      │ 5ms      │ Qdrant    │
# │ Filter P50   │ 20ms      │ 8ms      │ Qdrant    │
# │ Setup        │ 0 (embed) │ Docker   │ Chroma    │
# │ Code Lines   │ 25        │ 40       │ Chroma    │
# └──────────────┴───────────┴──────────┴───────────┘
```

---

## Bài 4: RAG Evaluation Pipeline
**Mục tiêu:** RAGAS evaluation, quality metrics

```python
# === YÊU CẦU ===
# Build evaluation pipeline cho RAG system
#
# 1. Tạo evaluation dataset (≥ 20 questions):
#    - question: câu hỏi
#    - ground_truth: câu trả lời đúng
#    - (contexts và answer sẽ được RAG tạo ra)
#
# 2. Chạy RAG pipeline cho mỗi question
#    - Lưu: question, answer, contexts, ground_truth
#
# 3. Evaluate với RAGAS:
#    - faithfulness (câu trả lời có đúng với context?)
#    - answer_relevancy (câu trả lời có liên quan câu hỏi?)
#    - context_precision (context có chính xác?)
#    - context_recall (context có đủ thông tin?)
#
# 4. Implement LLM-as-judge (custom):
#    - Dùng GPT-4o đánh giá quality 1-5
#
# 5. Tối ưu params cho đến khi đạt target:
#    - Faithfulness > 0.85
#    - Answer Relevancy > 0.80
#    - Thử thay đổi: chunk_size, top_k, embedding model

# pip install ragas datasets

# === OUTPUT MẪU ===
# Running evaluation on 20 questions...
#
# === RAGAS SCORES ===
# Faithfulness:      0.87 ✅ (target: 0.85)
# Answer Relevancy:  0.83 ✅ (target: 0.80)
# Context Precision:  0.78
# Context Recall:     0.75
#
# === PARAMETER TUNING ===
# chunk_size=300: faithfulness=0.82 ❌
# chunk_size=500: faithfulness=0.87 ✅ ← best
# chunk_size=800: faithfulness=0.84
```

---

## Bài 5: Multi-source RAG
**Mục tiêu:** RAG với nhiều nguồn dữ liệu

```python
# === YÊU CẦU ===
# Build RAG system kết hợp 3 nguồn dữ liệu:
#
# Source 1: PDF documents (company policies)
# Source 2: CSV/JSON data (employee list, product catalog)
# Source 3: Web pages (FAQ page, help docs)
#
# Features:
# 1. Unified ingestion pipeline:
#    - Tự nhận dạng loại nguồn
#    - Parse + chunk + embed tất cả
#    - Lưu metadata (source_type, source_name)
#
# 2. Search với source filtering:
#    - "Search all sources"
#    - "Only search PDFs"
#    - "Only search FAQ"
#
# 3. Source citation:
#    - Answer phải chỉ rõ thông tin từ nguồn nào
#    - "[PDF: handbook.pdf, page 5] Employees get 15 days..."
#
# 4. Incremental indexing:
#    - Thêm document mới mà không re-index toàn bộ
#    - Xóa document cũ

# === OUTPUT MẪU ===
# === MULTI-SOURCE RAG ===
# Sources indexed:
#   📄 PDFs: 3 files, 250 chunks
#   📊 CSV: 2 files, 100 records
#   🌐 Web: 5 pages, 80 chunks
#   Total: 430 chunks
#
# Query: "Who is the CTO and what is their leave policy?"
# 
# Answer: The CTO is John Smith [CSV: employees.csv].
# The leave policy states that executives get 20 days
# annual leave [PDF: handbook.pdf, page 12].
```

---

## 🏁 Tổng kết Phase 4

| # | Bài tập | Độ khó | Kỹ năng |
|---|---------|--------|---------|
| 1 | **Basic RAG** | ⭐⭐⭐ | RAG pipeline, ChromaDB |
| 2 | **Advanced RAG** | ⭐⭐⭐⭐ | Hybrid search, reranking |
| 3 | Vector DB Compare | ⭐⭐ | Qdrant, benchmarking |
| 4 | **RAG Evaluation** | ⭐⭐⭐ | RAGAS, metrics |
| 5 | Multi-source RAG | ⭐⭐⭐⭐ | Multiple data sources |

> ✅ **Hoàn thành ≥ 4/5 bài** → Sẵn sàng chuyển sang Phase 5!
