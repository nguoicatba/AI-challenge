# Phase 4 — RAG Pipeline & Vector Database

> ⏱️ **Thời gian:** 4–6 tuần | 📊 **Độ khó:** ⭐⭐⭐ Advanced
> 
> ⭐ **Đây là phase quan trọng nhất cho vị trí AI Engineer tại Vinsmart Future**

---

## 🎯 Mục tiêu Phase này

Sau khi hoàn thành Phase 4, bạn sẽ:
- ✅ Build end-to-end RAG pipeline production-grade
- ✅ Master vector databases (Qdrant, Weaviate, Pinecone)
- ✅ Implement hybrid search, reranking, query transformation
- ✅ Evaluate RAG với RAGAS framework (accuracy > 0.85)

---

## 📘 Tuần 1: RAG Fundamentals

### RAG Architecture tổng quan
```
┌─────────────────────────────────────────────────────────────┐
│                    RAG SYSTEM OVERVIEW                      │
└─────────────────────────────────────────────────────────────┘

  OFFLINE (Ingestion Pipeline)          ONLINE (Query Pipeline)
  ═══════════════════════════          ═══════════════════════

  ┌──────────┐                          ┌──────────┐
  │ Documents│                          │  User    │
  │ PDF,DOCX │                          │  Query   │
  │ HTML,CSV │                          └────┬─────┘
  └────┬─────┘                               │
       │                               ┌─────▼──────┐
  ┌────▼─────┐                         │   Query    │
  │  Parse & │                         │  Transform │
  │  Clean   │                         │ (expand,   │
  └────┬─────┘                         │  HyDE)     │
       │                               └─────┬──────┘
  ┌────▼─────┐                               │
  │  Chunk   │                         ┌─────▼──────┐
  │  Split   │                         │  Retrieve  │
  └────┬─────┘                         │  (vector + │
       │                               │   sparse)  │
  ┌────▼─────┐                         └─────┬──────┘
  │ Metadata │                               │
  │ Extract  │                         ┌─────▼──────┐
  └────┬─────┘                         │  Rerank    │
       │                               │  (cross-   │
  ┌────▼─────┐                         │  encoder)  │
  │ Embed &  │                         └─────┬──────┘
  │ Index    │──────── Vector DB ──────      │
  └──────────┘                         ┌─────▼──────┐
                                       │  Generate  │
                                       │  (LLM +    │
                                       │  context)  │
                                       └─────┬──────┘
                                             │
                                       ┌─────▼──────┐
                                       │  Response  │
                                       └────────────┘
```

### Document Loading & Parsing
```python
from pathlib import Path
from typing import Optional
from dataclasses import dataclass, field

@dataclass
class Document:
    """Đơn vị cơ bản trong RAG system."""
    content: str
    metadata: dict = field(default_factory=dict)
    doc_id: Optional[str] = None
    
    @property
    def token_count(self) -> int:
        return len(self.content.split()) * 1.3  # Rough estimate

# === PDF Loading ===
# pip install pymupdf
import fitz  # PyMuPDF

def load_pdf(filepath: str) -> list[Document]:
    """Load PDF và trả về list of Documents (per page)."""
    docs = []
    pdf = fitz.open(filepath)
    
    for page_num, page in enumerate(pdf):
        text = page.get_text("text")
        if text.strip():
            docs.append(Document(
                content=text.strip(),
                metadata={
                    "source": filepath,
                    "page": page_num + 1,
                    "total_pages": len(pdf),
                    "type": "pdf",
                },
            ))
    pdf.close()
    return docs

# === Web Loading ===
# pip install beautifulsoup4 requests
import requests
from bs4 import BeautifulSoup

def load_webpage(url: str) -> Document:
    """Load webpage và extract text."""
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, "html.parser")
    
    # Remove scripts, styles
    for tag in soup(["script", "style", "nav", "footer"]):
        tag.decompose()
    
    text = soup.get_text(separator="\n", strip=True)
    return Document(
        content=text,
        metadata={"source": url, "type": "webpage", "title": soup.title.string if soup.title else ""},
    )

# === Database Loading ===
import asyncpg

async def load_from_db(query: str, connection_url: str) -> list[Document]:
    """Load data từ PostgreSQL."""
    conn = await asyncpg.connect(connection_url)
    rows = await conn.fetch(query)
    
    docs = []
    for row in rows:
        docs.append(Document(
            content=str(dict(row)),
            metadata={"source": "database", "type": "db_record"},
        ))
    await conn.close()
    return docs
```

### ⭐ Chunking Strategies (Critical)
```python
from typing import Callable

# === 1. FIXED-SIZE CHUNKING ===
def chunk_fixed_size(
    text: str, 
    chunk_size: int = 500, 
    overlap: int = 50,
) -> list[str]:
    """Chia text thành chunks cố định với overlap."""
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunk = text[start:end]
        chunks.append(chunk.strip())
        start = end - overlap
    return [c for c in chunks if c]

# === 2. RECURSIVE CHARACTER SPLITTING (phổ biến nhất) ===
def chunk_recursive(
    text: str,
    chunk_size: int = 500,
    overlap: int = 50,
    separators: list[str] = None,
) -> list[str]:
    """Chia text theo hierarchy of separators."""
    if separators is None:
        separators = ["\n\n", "\n", ". ", " ", ""]
    
    chunks = []
    
    def _split(text: str, sep_idx: int = 0) -> list[str]:
        if len(text) <= chunk_size:
            return [text]
        
        if sep_idx >= len(separators):
            return [text[:chunk_size]]
        
        sep = separators[sep_idx]
        parts = text.split(sep) if sep else list(text)
        
        result = []
        current_chunk = ""
        
        for part in parts:
            test_chunk = current_chunk + sep + part if current_chunk else part
            if len(test_chunk) <= chunk_size:
                current_chunk = test_chunk
            else:
                if current_chunk:
                    result.append(current_chunk)
                if len(part) > chunk_size:
                    result.extend(_split(part, sep_idx + 1))
                else:
                    current_chunk = part
        
        if current_chunk:
            result.append(current_chunk)
        
        return result
    
    return [c.strip() for c in _split(text) if c.strip()]

# === 3. SEMANTIC CHUNKING ===
from sentence_transformers import SentenceTransformer
import numpy as np

def chunk_semantic(
    text: str,
    model_name: str = "all-MiniLM-L6-v2",
    threshold: float = 0.5,
    min_chunk_size: int = 100,
) -> list[str]:
    """Chia text dựa trên semantic similarity giữa các câu."""
    model = SentenceTransformer(model_name)
    
    # Split into sentences
    sentences = [s.strip() for s in text.split(". ") if s.strip()]
    if not sentences:
        return [text]
    
    # Get embeddings
    embeddings = model.encode(sentences)
    
    # Calculate similarity between consecutive sentences
    chunks = []
    current_chunk = [sentences[0]]
    
    for i in range(1, len(sentences)):
        similarity = np.dot(embeddings[i], embeddings[i-1]) / (
            np.linalg.norm(embeddings[i]) * np.linalg.norm(embeddings[i-1])
        )
        
        if similarity < threshold and len(". ".join(current_chunk)) >= min_chunk_size:
            chunks.append(". ".join(current_chunk))
            current_chunk = [sentences[i]]
        else:
            current_chunk.append(sentences[i])
    
    if current_chunk:
        chunks.append(". ".join(current_chunk))
    
    return chunks

# === COMPARISON ===
"""
┌──────────────┬───────────┬──────────┬───────────┬────────────┐
│ Strategy     │ Quality   │ Speed    │ Best For  │ Complexity │
├──────────────┼───────────┼──────────┼───────────┼────────────┤
│ Fixed Size   │ ⭐⭐      │ ⭐⭐⭐⭐⭐│ Quick POC │ Easy       │
│ Recursive    │ ⭐⭐⭐⭐  │ ⭐⭐⭐⭐ │ General   │ Medium     │
│ Semantic     │ ⭐⭐⭐⭐⭐│ ⭐⭐    │ Quality   │ Hard       │
│ Document-    │ ⭐⭐⭐⭐⭐│ ⭐⭐⭐  │ Structured│ Medium     │
│ aware        │           │          │ docs      │            │
└──────────────┴───────────┴──────────┴───────────┴────────────┘

⭐ Rule of thumb:
- Chunk size 200-500 tokens cho general use
- Overlap 10-20% of chunk size
- Semantic chunking cho documents chất lượng cao
"""
```

### Embeddings
```python
from openai import OpenAI
from sentence_transformers import SentenceTransformer
import numpy as np

# === OPENAI EMBEDDINGS ===
client = OpenAI()

def embed_openai(texts: list[str], model: str = "text-embedding-3-small") -> list[list[float]]:
    """Generate embeddings using OpenAI API."""
    response = client.embeddings.create(
        model=model,
        input=texts,
    )
    return [item.embedding for item in response.data]

# === LOCAL EMBEDDINGS (sentence-transformers) ===
model = SentenceTransformer("all-MiniLM-L6-v2")  # 384 dims

def embed_local(texts: list[str]) -> np.ndarray:
    """Generate embeddings locally (free, no API)."""
    return model.encode(texts, normalize_embeddings=True)

# === SIMILARITY ===
def cosine_similarity(a: list[float], b: list[float]) -> float:
    a, b = np.array(a), np.array(b)
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

# Test
emb1 = embed_local(["AI Engineer job description"])
emb2 = embed_local(["Machine Learning developer position"])
emb3 = embed_local(["Best pizza recipe"])

print(f"Similar: {cosine_similarity(emb1[0], emb2[0]):.4f}")  # ~0.75
print(f"Different: {cosine_similarity(emb1[0], emb3[0]):.4f}") # ~0.15

"""
⭐ Embedding Model Comparison:
┌──────────────────────────┬──────┬──────────┬───────────┐
│ Model                    │ Dims │ Quality  │ Cost      │
├──────────────────────────┼──────┼──────────┼───────────┤
│ text-embedding-3-small   │ 1536 │ ⭐⭐⭐⭐ │ $0.02/1M  │
│ text-embedding-3-large   │ 3072 │ ⭐⭐⭐⭐⭐│ $0.13/1M  │
│ all-MiniLM-L6-v2 (local) │ 384 │ ⭐⭐⭐  │ Free      │
│ bge-large-en-v1.5 (local)│ 1024 │ ⭐⭐⭐⭐ │ Free      │
│ Cohere embed-v3          │ 1024 │ ⭐⭐⭐⭐⭐│ $0.10/1M  │
│ multilingual-e5-large    │ 1024 │ ⭐⭐⭐⭐ │ Free (VN!)│
└──────────────────────────┴──────┴──────────┴───────────┘
"""
```

---

## 📘 Tuần 2: Vector Databases

### Qdrant (Recommended cho production)
```python
# pip install qdrant-client
from qdrant_client import QdrantClient
from qdrant_client.models import (
    Distance, VectorParams, PointStruct,
    Filter, FieldCondition, MatchValue, Range,
)
import uuid

# === CONNECT ===
# Local
client = QdrantClient(path="./qdrant_data")
# Docker: docker run -p 6333:6333 qdrant/qdrant
# client = QdrantClient(host="localhost", port=6333)
# Cloud: client = QdrantClient(url="https://xxx.qdrant.io", api_key="...")

COLLECTION = "documents"
VECTOR_DIM = 384  # all-MiniLM-L6-v2

# === CREATE COLLECTION ===
client.create_collection(
    collection_name=COLLECTION,
    vectors_config=VectorParams(
        size=VECTOR_DIM,
        distance=Distance.COSINE,
    ),
)

# === INSERT ===
def index_documents(documents: list[Document], embeddings: np.ndarray):
    points = [
        PointStruct(
            id=str(uuid.uuid4()),
            vector=embedding.tolist(),
            payload={
                "content": doc.content,
                "source": doc.metadata.get("source", ""),
                "page": doc.metadata.get("page", 0),
                "type": doc.metadata.get("type", ""),
            },
        )
        for doc, embedding in zip(documents, embeddings)
    ]
    
    # Batch insert (1000 points per batch)
    batch_size = 100
    for i in range(0, len(points), batch_size):
        batch = points[i:i + batch_size]
        client.upsert(collection_name=COLLECTION, points=batch)

# === SEARCH ===
def search(query: str, top_k: int = 5, filters: dict = None) -> list[dict]:
    query_embedding = embed_local([query])[0]
    
    # Build filter
    search_filter = None
    if filters:
        conditions = []
        if "type" in filters:
            conditions.append(
                FieldCondition(key="type", match=MatchValue(value=filters["type"]))
            )
        if "page" in filters:
            conditions.append(
                FieldCondition(key="page", range=Range(gte=filters["page"]))
            )
        if conditions:
            search_filter = Filter(must=conditions)
    
    results = client.search(
        collection_name=COLLECTION,
        query_vector=query_embedding.tolist(),
        limit=top_k,
        query_filter=search_filter,
    )
    
    return [
        {
            "content": hit.payload["content"],
            "source": hit.payload["source"],
            "score": hit.score,
        }
        for hit in results
    ]
```

### ChromaDB (Nhanh cho prototyping)
```python
# pip install chromadb
import chromadb
from chromadb.config import Settings

# === SETUP ===
client = chromadb.PersistentClient(path="./chroma_data")
# Hoặc in-memory: client = chromadb.Client()

collection = client.get_or_create_collection(
    name="documents",
    metadata={"hnsw:space": "cosine"},
)

# === INSERT ===
collection.add(
    ids=["doc1", "doc2", "doc3"],
    documents=["AI Engineer role", "Machine Learning basics", "Pizza recipe"],
    metadatas=[
        {"source": "jd.pdf", "type": "pdf"},
        {"source": "ml.pdf", "type": "pdf"},
        {"source": "food.pdf", "type": "pdf"},
    ],
    # embeddings will be auto-generated if not provided
)

# === SEARCH ===
results = collection.query(
    query_texts=["What skills does an AI Engineer need?"],
    n_results=3,
    where={"type": "pdf"},  # Metadata filter
)

for doc, score in zip(results["documents"][0], results["distances"][0]):
    print(f"[{score:.4f}] {doc[:100]}")
```

---

## 📘 Tuần 3: Advanced RAG Techniques

### Hybrid Search (Dense + Sparse)
```python
# pip install rank_bm25
from rank_bm25 import BM25Okapi
import numpy as np

class HybridRetriever:
    """Kết hợp semantic search (dense) + keyword search (sparse)."""
    
    def __init__(self, documents: list[Document], embedding_model):
        self.documents = documents
        self.embedding_model = embedding_model
        
        # Build dense index (embeddings)
        texts = [doc.content for doc in documents]
        self.embeddings = embedding_model.encode(texts, normalize_embeddings=True)
        
        # Build sparse index (BM25)
        tokenized = [text.lower().split() for text in texts]
        self.bm25 = BM25Okapi(tokenized)
    
    def search(
        self,
        query: str,
        top_k: int = 10,
        alpha: float = 0.5,  # 0 = pure sparse, 1 = pure dense
    ) -> list[dict]:
        """Hybrid search with weighted combination."""
        
        # Dense scores
        query_embedding = self.embedding_model.encode([query], normalize_embeddings=True)[0]
        dense_scores = np.dot(self.embeddings, query_embedding)
        
        # Sparse scores (BM25)
        sparse_scores = self.bm25.get_scores(query.lower().split())
        
        # Normalize both to [0, 1]
        if dense_scores.max() > dense_scores.min():
            dense_norm = (dense_scores - dense_scores.min()) / (dense_scores.max() - dense_scores.min())
        else:
            dense_norm = np.zeros_like(dense_scores)
        
        if sparse_scores.max() > sparse_scores.min():
            sparse_norm = (sparse_scores - sparse_scores.min()) / (sparse_scores.max() - sparse_scores.min())
        else:
            sparse_norm = np.zeros_like(sparse_scores)
        
        # Weighted combination
        combined = alpha * dense_norm + (1 - alpha) * sparse_norm
        
        # Top-k
        top_indices = np.argsort(combined)[::-1][:top_k]
        
        return [
            {
                "content": self.documents[i].content,
                "score": float(combined[i]),
                "dense_score": float(dense_scores[i]),
                "sparse_score": float(sparse_scores[i]),
            }
            for i in top_indices
        ]
```

### Reranking (⭐ Tăng accuracy đáng kể)
```python
# pip install sentence-transformers
from sentence_transformers import CrossEncoder

class Reranker:
    """Cross-encoder reranking cho top-k results."""
    
    def __init__(self, model_name: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"):
        self.model = CrossEncoder(model_name)
    
    def rerank(
        self, 
        query: str, 
        documents: list[dict], 
        top_k: int = 5,
    ) -> list[dict]:
        """Rerank documents based on relevance to query."""
        
        # Create query-document pairs
        pairs = [(query, doc["content"]) for doc in documents]
        
        # Score with cross-encoder
        scores = self.model.predict(pairs)
        
        # Add scores and sort
        for doc, score in zip(documents, scores):
            doc["rerank_score"] = float(score)
        
        reranked = sorted(documents, key=lambda x: x["rerank_score"], reverse=True)
        return reranked[:top_k]

# Pipeline: Retrieve 20 → Rerank → Top 5
retriever = HybridRetriever(docs, model)
reranker = Reranker()

results = retriever.search("What is RAG?", top_k=20)
top_results = reranker.rerank("What is RAG?", results, top_k=5)
```

### Query Transformation
```python
from openai import OpenAI

client = OpenAI()

# === 1. QUERY EXPANSION ===
def expand_query(query: str) -> list[str]:
    """Tạo nhiều biến thể của query để tăng recall."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"""
Generate 3 alternative search queries for: "{query}"

Rules:
- Each query should capture a different aspect
- Use different words/synonyms
- Keep the same intent

Return as JSON: {{"queries": ["q1", "q2", "q3"]}}
""",
        }],
        response_format={"type": "json_object"},
    )
    import json
    return json.loads(response.choices[0].message.content)["queries"]

# === 2. HyDE (Hypothetical Document Embedding) ===
def hyde_transform(query: str) -> str:
    """Tạo hypothetical answer, rồi dùng answer đó để search."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"""
Write a short, factual paragraph that would answer this question:
"{query}"

Write as if you are writing a textbook. Be specific and detailed.
""",
        }],
    )
    return response.choices[0].message.content
    # Embed hypothetical answer → search → lấy real docs

# === 3. STEP-BACK PROMPTING ===
def step_back(query: str) -> str:
    """Tạo broader question để lấy context rộng hơn."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "user",
            "content": f"""
Given the question: "{query}"

Generate a more general "step-back" question that would provide 
broader context helpful for answering the original question.

Only return the step-back question, nothing else.
""",
        }],
    )
    return response.choices[0].message.content
```

### Full RAG Pipeline
```python
from openai import OpenAI
from dataclasses import dataclass

@dataclass
class RAGConfig:
    chunk_size: int = 500
    chunk_overlap: int = 50
    top_k_retrieve: int = 20
    top_k_rerank: int = 5
    embedding_model: str = "all-MiniLM-L6-v2"
    llm_model: str = "gpt-4o"
    temperature: float = 0.1
    hybrid_alpha: float = 0.6

class RAGPipeline:
    def __init__(self, config: RAGConfig = None):
        self.config = config or RAGConfig()
        self.client = OpenAI()
        self.retriever = None  # Initialized after indexing
        self.reranker = Reranker()
    
    def ingest(self, documents: list[Document]) -> None:
        """Index documents vào retriever."""
        model = SentenceTransformer(self.config.embedding_model)
        
        # Chunk
        all_chunks = []
        for doc in documents:
            chunks = chunk_recursive(
                doc.content, 
                chunk_size=self.config.chunk_size,
                overlap=self.config.chunk_overlap,
            )
            for chunk in chunks:
                all_chunks.append(Document(
                    content=chunk,
                    metadata=doc.metadata,
                ))
        
        self.retriever = HybridRetriever(all_chunks, model)
        print(f"✅ Indexed {len(all_chunks)} chunks from {len(documents)} documents")
    
    def query(self, question: str) -> dict:
        """Full RAG query pipeline."""
        
        # 1. Retrieve
        retrieved = self.retriever.search(
            question, 
            top_k=self.config.top_k_retrieve,
            alpha=self.config.hybrid_alpha,
        )
        
        # 2. Rerank
        top_docs = self.reranker.rerank(
            question, retrieved, 
            top_k=self.config.top_k_rerank,
        )
        
        # 3. Build context
        context = "\n\n---\n\n".join([doc["content"] for doc in top_docs])
        
        # 4. Generate
        response = self.client.chat.completions.create(
            model=self.config.llm_model,
            temperature=self.config.temperature,
            messages=[
                {"role": "system", "content": """
You are a helpful assistant that answers questions based on the provided context.

Rules:
1. Only answer based on the provided context
2. If the context doesn't contain the answer, say "I don't have enough information"
3. Cite which parts of the context support your answer
4. Be concise and accurate
"""},
                {"role": "user", "content": f"""
Context:
{context}

Question: {question}

Answer:
"""},
            ],
        )
        
        answer = response.choices[0].message.content
        
        return {
            "question": question,
            "answer": answer,
            "sources": [
                {"content": doc["content"][:200], "score": doc["rerank_score"]}
                for doc in top_docs
            ],
            "tokens_used": response.usage.total_tokens,
        }

# === USAGE ===
rag = RAGPipeline(RAGConfig(
    chunk_size=400,
    top_k_rerank=5,
    llm_model="gpt-4o-mini",  # Cost-effective
))

# Ingest
docs = load_pdf("company_handbook.pdf")
rag.ingest(docs)

# Query
result = rag.query("What is the leave policy?")
print(result["answer"])
print(f"Sources: {len(result['sources'])}")
```

---

## 📘 Tuần 4: RAG Evaluation

### RAGAS Framework
```python
# pip install ragas
from ragas import evaluate
from ragas.metrics import (
    faithfulness,
    answer_relevancy,
    context_precision,
    context_recall,
)
from datasets import Dataset

# Chuẩn bị evaluation dataset
eval_data = {
    "question": [
        "What is the company leave policy?",
        "How to submit expense reports?",
    ],
    "answer": [
        rag.query("What is the company leave policy?")["answer"],
        rag.query("How to submit expense reports?")["answer"],
    ],
    "contexts": [
        [doc["content"] for doc in rag.query("What is the company leave policy?")["sources"]],
        [doc["content"] for doc in rag.query("How to submit expense reports?")["sources"]],
    ],
    "ground_truth": [
        "Employees get 15 days annual leave, 10 days sick leave...",
        "Submit expense reports through the HR portal within 30 days...",
    ],
}

dataset = Dataset.from_dict(eval_data)

# Evaluate
results = evaluate(
    dataset=dataset,
    metrics=[faithfulness, answer_relevancy, context_precision, context_recall],
)

print(results)
# {
#   'faithfulness': 0.87,        # Câu trả lời có faithful với context?
#   'answer_relevancy': 0.92,    # Câu trả lời có liên quan đến question?
#   'context_precision': 0.85,   # Retrieved context có chính xác?
#   'context_recall': 0.80,      # Retrieved context có đủ info?
# }
```

### Custom Evaluation Pipeline
```python
from openai import OpenAI
import json

class RAGEvaluator:
    """Custom evaluator using LLM-as-a-judge."""
    
    def __init__(self):
        self.client = OpenAI()
    
    def evaluate_faithfulness(self, answer: str, context: str) -> float:
        """Check if answer is grounded in context (no hallucination)."""
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            response_format={"type": "json_object"},
            messages=[{
                "role": "user",
                "content": f"""
Evaluate if the Answer is fully supported by the Context.

Context: {context}

Answer: {answer}

Score the faithfulness from 0.0 to 1.0:
- 1.0: Every claim in the answer is supported by the context
- 0.5: Some claims are supported, some are not
- 0.0: The answer contradicts or adds information not in context

Return: {{"score": <float>, "explanation": "<why>"}}
""",
            }],
        )
        return json.loads(response.choices[0].message.content)["score"]
    
    def evaluate_batch(self, test_cases: list[dict]) -> dict:
        """Evaluate a batch of test cases."""
        scores = {
            "faithfulness": [],
            "relevancy": [],
        }
        
        for case in test_cases:
            faith = self.evaluate_faithfulness(case["answer"], case["context"])
            scores["faithfulness"].append(faith)
        
        return {
            metric: sum(values) / len(values)
            for metric, values in scores.items()
        }
```

---

## 📝 Bài tập Phase 4

1. **Basic RAG** – PDF Q&A chatbot (ChromaDB + OpenAI)
2. **Advanced RAG** – Hybrid search + reranking + query expansion
3. **Multi-source RAG** – PDF + Database + Web trong cùng 1 pipeline
4. **RAG Evaluation** – RAGAS evaluation pipeline, tuning để đạt metric targets
5. **Vietnamese RAG** – RAG system cho tài liệu tiếng Việt (multilingual embeddings)

---

## 🏁 Checklist hoàn thành Phase 4

- [ ] Document loading: PDF, DOCX, HTML, Database
- [ ] Chunking: Fixed, Recursive, Semantic
- [ ] Embeddings: OpenAI + Local (sentence-transformers)
- [ ] Vector DB: Qdrant hoặc ChromaDB (hoàn chỉnh)
- [ ] **Hybrid search** (dense + BM25) ⭐
- [ ] **Reranking** (cross-encoder) ⭐
- [ ] Query transformation (expansion, HyDE, step-back)
- [ ] Full RAG pipeline end-to-end
- [ ] **RAGAS evaluation (Faithfulness > 0.85)** ⭐
- [ ] Metadata filtering & advanced retrieval

---

## ➡️ Tiếp theo: [Phase 5 — Agentic AI & Multi-Agent Systems](../phase-5-agentic-ai-multi-agent/README.md)
