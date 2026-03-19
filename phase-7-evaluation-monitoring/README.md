# Phase 7 — Evaluation, Monitoring & Optimization

> ⏱️ **Thời gian:** 3–4 tuần | 📊 **Độ khó:** ⭐⭐⭐ Advanced

---

## 🎯 Mục tiêu Phase này

Sau khi hoàn thành Phase 7, bạn sẽ:
- ✅ Build automated evaluation pipeline cho LLM/RAG
- ✅ Setup monitoring & observability cho AI production
- ✅ Detect & handle hallucination, model drift
- ✅ Optimize latency, token cost, retrieval accuracy

---

## 📘 Tuần 1: LLM Evaluation

### LLM-as-a-Judge
```python
from openai import OpenAI
import json
from dataclasses import dataclass

@dataclass
class EvalResult:
    score: float          # 0.0 - 1.0
    reasoning: str
    metric: str

class LLMEvaluator:
    """Evaluate LLM outputs using another LLM as judge."""
    
    def __init__(self, model: str = "gpt-4o"):
        self.client = OpenAI()
        self.model = model
    
    def evaluate_faithfulness(self, question: str, answer: str, context: str) -> EvalResult:
        """Does the answer stick to what's in the context? (Hallucination check)"""
        response = self.client.chat.completions.create(
            model=self.model,
            response_format={"type": "json_object"},
            messages=[{
                "role": "user",
                "content": f"""
You are evaluating an AI assistant's answer for faithfulness.

QUESTION: {question}
CONTEXT (source of truth): {context}
ANSWER (to evaluate): {answer}

Evaluate:
1. Is every claim in the ANSWER supported by the CONTEXT?
2. Does the ANSWER add information not found in the CONTEXT?
3. Does the ANSWER contradict the CONTEXT?

Score (0.0 to 1.0):
- 1.0 = perfectly faithful, every claim supported
- 0.7 = mostly faithful, minor unsupported claims
- 0.3 = partially faithful, significant unsupported claims
- 0.0 = unfaithful, contradicts context or fully hallucinated

Return JSON: {{"score": <float>, "reasoning": "<explanation>", "unsupported_claims": ["..."]}}
""",
            }],
        )
        data = json.loads(response.choices[0].message.content)
        return EvalResult(score=data["score"], reasoning=data["reasoning"], metric="faithfulness")
    
    def evaluate_relevancy(self, question: str, answer: str) -> EvalResult:
        """Does the answer actually address the question?"""
        response = self.client.chat.completions.create(
            model=self.model,
            response_format={"type": "json_object"},
            messages=[{
                "role": "user",
                "content": f"""
Evaluate if the ANSWER is relevant to the QUESTION.

QUESTION: {question}
ANSWER: {answer}

Score (0.0 to 1.0):
- 1.0 = directly answers the question with useful information
- 0.5 = partially relevant but misses key aspects
- 0.0 = completely irrelevant

Return JSON: {{"score": <float>, "reasoning": "<explanation>"}}
""",
            }],
        )
        data = json.loads(response.choices[0].message.content)
        return EvalResult(score=data["score"], reasoning=data["reasoning"], metric="relevancy")
    
    def run_eval_suite(self, test_cases: list[dict]) -> dict:
        """Run full evaluation suite."""
        results = {"faithfulness": [], "relevancy": []}
        
        for i, case in enumerate(test_cases):
            print(f"Evaluating {i+1}/{len(test_cases)}...")
            
            faith = self.evaluate_faithfulness(
                case["question"], case["answer"], case["context"]
            )
            results["faithfulness"].append(faith.score)
            
            rel = self.evaluate_relevancy(case["question"], case["answer"])
            results["relevancy"].append(rel.score)
        
        summary = {
            metric: {
                "mean": sum(scores) / len(scores),
                "min": min(scores),
                "max": max(scores),
                "count": len(scores),
            }
            for metric, scores in results.items()
        }
        
        print("\n📊 Evaluation Results:")
        for metric, stats in summary.items():
            print(f"  {metric}: {stats['mean']:.3f} (min={stats['min']:.3f}, max={stats['max']:.3f})")
        
        return summary
```

### Hallucination Detection Pipeline
```python
class HallucinationDetector:
    """Multi-strategy hallucination detection."""
    
    def __init__(self):
        self.client = OpenAI()
    
    def detect(self, answer: str, context: str) -> dict:
        """Run multiple detection strategies."""
        results = {
            "nli_check": self._nli_check(answer, context),
            "claim_verification": self._verify_claims(answer, context),
            "confidence": self._confidence_check(answer),
        }
        
        # Aggregate
        scores = [r["score"] for r in results.values()]
        results["overall_score"] = sum(scores) / len(scores)
        results["is_hallucination"] = results["overall_score"] < 0.7
        
        return results
    
    def _nli_check(self, answer: str, context: str) -> dict:
        """Natural Language Inference check."""
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            response_format={"type": "json_object"},
            messages=[{
                "role": "user",
                "content": f"""
For each sentence in the ANSWER, determine if it is:
- ENTAILED: supported by the CONTEXT
- NEUTRAL: not contradicted but not directly supported
- CONTRADICTED: conflicts with the CONTEXT

CONTEXT: {context}
ANSWER: {answer}

Return JSON: {{
  "sentences": [
    {{"text": "...", "label": "ENTAILED|NEUTRAL|CONTRADICTED"}}
  ],
  "score": <float 0-1 based on ratio of ENTAILED sentences>
}}
""",
            }],
        )
        return json.loads(response.choices[0].message.content)
    
    def _verify_claims(self, answer: str, context: str) -> dict:
        """Extract and verify individual claims."""
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",
            response_format={"type": "json_object"},
            messages=[{
                "role": "user",
                "content": f"""
1. Extract all factual claims from the ANSWER.
2. For each claim, check if it's supported by the CONTEXT.

CONTEXT: {context}
ANSWER: {answer}

Return JSON: {{
  "claims": [
    {{"claim": "...", "supported": true/false, "evidence": "..."}}
  ],
  "score": <float 0-1 based on ratio of supported claims>
}}
""",
            }],
        )
        return json.loads(response.choices[0].message.content)
    
    def _confidence_check(self, answer: str) -> dict:
        """Check for hedging language that might indicate uncertainty."""
        hedging_phrases = [
            "I think", "probably", "might be", "I'm not sure",
            "it's possible", "perhaps", "likely", "maybe",
        ]
        hedging_count = sum(1 for phrase in hedging_phrases if phrase.lower() in answer.lower())
        score = max(0, 1 - hedging_count * 0.15)
        return {"score": score, "hedging_count": hedging_count}
```

---

## 📘 Tuần 2: Monitoring & Observability

### LangFuse Integration (Open-source LLM monitoring)
```python
# pip install langfuse
from langfuse import Langfuse
from langfuse.decorators import observe, langfuse_context
import time

# Initialize
langfuse = Langfuse(
    public_key="pk-...",
    secret_key="sk-...",
    host="http://localhost:3000",  # Self-hosted
)

# === TRACE DECORATOR ===
@observe()
def rag_query(question: str) -> dict:
    """Full RAG query with automatic tracing."""
    
    # Retrieve
    with langfuse_context.update_current_observation(name="retrieve"):
        results = retriever.search(question, top_k=10)
        langfuse_context.update_current_observation(
            metadata={"result_count": len(results)}
        )
    
    # Rerank
    with langfuse_context.update_current_observation(name="rerank"):
        top_docs = reranker.rerank(question, results, top_k=5)
    
    # Generate
    with langfuse_context.update_current_observation(name="generate"):
        answer = generate_answer(question, top_docs)
        langfuse_context.update_current_observation(
            metadata={"token_count": answer["tokens_used"]}
        )
    
    # Score
    langfuse_context.score_current_trace(
        name="user_feedback",
        value=1,  # Collected from user
    )
    
    return answer

# === CUSTOM METRICS ===
class MetricsCollector:
    """Collect and report custom metrics."""
    
    def __init__(self):
        self.metrics: dict[str, list] = {
            "latency_ms": [],
            "token_count": [],
            "retrieval_score": [],
            "faithfulness": [],
        }
    
    def record(self, metric: str, value: float):
        self.metrics[metric].append(value)
    
    def report(self) -> dict:
        summary = {}
        for metric, values in self.metrics.items():
            if values:
                import numpy as np
                arr = np.array(values)
                summary[metric] = {
                    "p50": float(np.percentile(arr, 50)),
                    "p95": float(np.percentile(arr, 95)),
                    "p99": float(np.percentile(arr, 99)),
                    "mean": float(np.mean(arr)),
                    "count": len(arr),
                }
        return summary
```

### Prometheus + Grafana Metrics
```python
# pip install prometheus-client
from prometheus_client import Counter, Histogram, Gauge, start_http_server
from functools import wraps
import time

# Define metrics
REQUEST_COUNT = Counter(
    "rag_requests_total",
    "Total RAG requests",
    ["endpoint", "status"],
)

REQUEST_LATENCY = Histogram(
    "rag_request_duration_seconds",
    "RAG request latency",
    ["endpoint"],
    buckets=[0.1, 0.5, 1.0, 2.0, 5.0, 10.0, 30.0],
)

TOKEN_USAGE = Counter(
    "rag_tokens_total",
    "Total tokens used",
    ["model", "type"],  # type = input/output
)

ACTIVE_REQUESTS = Gauge(
    "rag_active_requests",
    "Currently active RAG requests",
)

RETRIEVAL_SCORE = Histogram(
    "rag_retrieval_score",
    "Retrieval relevance scores",
    buckets=[0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0],
)

# Decorator for automatic metrics
def track_metrics(endpoint: str):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, **kwargs):
            ACTIVE_REQUESTS.inc()
            start_time = time.time()
            
            try:
                result = await func(*args, **kwargs)
                REQUEST_COUNT.labels(endpoint=endpoint, status="success").inc()
                return result
            except Exception as e:
                REQUEST_COUNT.labels(endpoint=endpoint, status="error").inc()
                raise
            finally:
                duration = time.time() - start_time
                REQUEST_LATENCY.labels(endpoint=endpoint).observe(duration)
                ACTIVE_REQUESTS.dec()
        
        return wrapper
    return decorator

# Usage in FastAPI
@app.get("/query")
@track_metrics("rag_query")
async def query_endpoint(q: str):
    result = await rag_pipeline.query(q)
    TOKEN_USAGE.labels(model="gpt-4o", type="total").inc(result["tokens_used"])
    return result

# Start metrics server
start_http_server(9100)  # Prometheus scrapes from here
```

---

## 📘 Tuần 3: Performance Optimization

### Caching Strategies
```python
import hashlib
import json
import numpy as np
from typing import Optional

class SemanticCache:
    """Cache RAG responses based on semantic similarity."""
    
    def __init__(self, embedding_model, similarity_threshold: float = 0.95):
        self.embedding_model = embedding_model
        self.threshold = similarity_threshold
        self.cache: list[dict] = []  # In production, use Redis
    
    def _get_key(self, query: str) -> np.ndarray:
        return self.embedding_model.encode([query])[0]
    
    def get(self, query: str) -> Optional[dict]:
        """Find cached response for similar query."""
        query_embedding = self._get_key(query)
        
        best_match = None
        best_score = 0
        
        for entry in self.cache:
            similarity = np.dot(query_embedding, entry["embedding"]) / (
                np.linalg.norm(query_embedding) * np.linalg.norm(entry["embedding"])
            )
            if similarity > self.threshold and similarity > best_score:
                best_score = similarity
                best_match = entry
        
        if best_match:
            print(f"🎯 Cache HIT (similarity: {best_score:.4f})")
            return best_match["response"]
        
        print("❌ Cache MISS")
        return None
    
    def set(self, query: str, response: dict) -> None:
        """Cache a response."""
        embedding = self._get_key(query)
        self.cache.append({
            "query": query,
            "embedding": embedding,
            "response": response,
        })

# === EXACT CACHE (Redis) ===
import redis
import hashlib

class ExactCache:
    def __init__(self, redis_url: str = "redis://localhost:6379", ttl: int = 3600):
        self.redis = redis.from_url(redis_url)
        self.ttl = ttl
    
    def _key(self, query: str) -> str:
        return f"rag:cache:{hashlib.md5(query.encode()).hexdigest()}"
    
    def get(self, query: str) -> Optional[dict]:
        data = self.redis.get(self._key(query))
        return json.loads(data) if data else None
    
    def set(self, query: str, response: dict):
        self.redis.set(self._key(query), json.dumps(response), ex=self.ttl)
```

### Model Router (Cost Optimization)
```python
class ModelRouter:
    """Route queries to appropriate model based on complexity."""
    
    def __init__(self):
        self.client = OpenAI()
    
    def classify_complexity(self, query: str) -> str:
        """Quickly classify query complexity."""
        response = self.client.chat.completions.create(
            model="gpt-4o-mini",  # Cheap model for classification
            max_tokens=10,
            messages=[{
                "role": "user",
                "content": f"""
Classify this query's complexity: "{query}"
Respond with ONE word: SIMPLE, MEDIUM, or COMPLEX

SIMPLE: factual lookup, simple questions
MEDIUM: requires some reasoning or analysis
COMPLEX: multi-step reasoning, code generation, complex analysis
""",
            }],
        )
        return response.choices[0].message.content.strip().upper()
    
    def route(self, query: str) -> str:
        """Route to best model for the task."""
        complexity = self.classify_complexity(query)
        
        model_map = {
            "SIMPLE": "gpt-4o-mini",      # $0.15/1M input
            "MEDIUM": "gpt-4o-mini",      # $0.15/1M input
            "COMPLEX": "gpt-4o",          # $2.50/1M input
        }
        
        model = model_map.get(complexity, "gpt-4o-mini")
        print(f"🔀 Routing [{complexity}] → {model}")
        return model
```

### Latency Optimization Checklist
```
┌───────────────────────────────────────────────────────────┐
│           LATENCY OPTIMIZATION STRATEGIES                 │
├───────────────────────────────────────────────────────────┤
│                                                           │
│ 1. STREAMING RESPONSES (feels faster)                     │
│    ├── Stream LLM output token by token                  │
│    └── Show "thinking" indicator during retrieval         │
│                                                           │
│ 2. CACHING                                               │
│    ├── Exact match cache (Redis, TTL=1hr)                │
│    ├── Semantic cache (similarity > 0.95)                │
│    └── Prompt caching (Anthropic, OpenAI)                │
│                                                           │
│ 3. ASYNC PROCESSING                                      │
│    ├── Parallel retrieval + reranking                    │
│    ├── Async embedding generation                        │
│    └── Background ingestion pipeline                     │
│                                                           │
│ 4. MODEL SELECTION                                        │
│    ├── Route simple → fast model                         │
│    ├── Route complex → smart model                       │
│    └── Use smaller models where acceptable               │
│                                                           │
│ 5. INFRASTRUCTURE                                         │
│    ├── Connection pooling (DB, vector DB)                │
│    ├── Load balancing across replicas                    │
│    ├── Edge caching (CDN for static responses)           │
│    └── GPU inference for local models                    │
│                                                           │
│ TARGET: P50 < 1s, P95 < 3s, P99 < 5s                   │
└───────────────────────────────────────────────────────────┘
```

---

## 📝 Bài tập Phase 7

1. **Eval Pipeline** – Build automated evaluation (RAGAS + custom LLM-as-judge)
2. **Hallucination Detector** – Multi-strategy detection, test trên 50 samples
3. **Monitoring Stack** – LangFuse + Prometheus + Grafana dashboard
4. **Caching Layer** – Implement semantic + exact cache, measure cache hit rate
5. **Model Router** – Complex routing logic, benchmark cost savings

---

## 🏁 Checklist hoàn thành Phase 7

- [ ] LLM-as-a-Judge evaluation pipeline
- [ ] Hallucination detection (NLI + claim verification)
- [ ] RAGAS evaluation: Faithfulness > 0.85
- [ ] LangFuse / monitoring dashboard setup
- [ ] Prometheus metrics + Grafana dashboards
- [ ] **Semantic caching (30%+ cost savings)** ⭐
- [ ] **Model routing (cost optimization)** ⭐
- [ ] Latency benchmarks: P95 < 3s
- [ ] Drift detection awareness

---

## ➡️ Tiếp theo: [Phase 8 — Capstone Projects](../phase-8-capstone-projects/README.md)
