# 🚀 AI ENGINEER ROADMAP – ZERO TO HERO
## Vinsmart Future (Vingroup) – Agentic AI / RAG / LLM

> **Mục tiêu:** Đưa bạn từ con số **0** → sẵn sàng apply vị trí **AI Engineer (Mid–Senior)** tại Vinsmart Future, có khả năng xây dựng **Agentic AI systems, RAG pipelines, multi-agent workflows** chạy production thật.

---

## 📋 Mục lục

| Phase | Nội dung | Thời gian ước lượng |
|-------|----------|---------------------|
| [Phase 0](#phase-0--nền-tảng-lập-trình--tư-duy-kỹ-sư) | Nền tảng lập trình & tư duy kỹ sư | 4–6 tuần |
| [Phase 1](#phase-1--python-nâng-cao--backend) | Python nâng cao & Backend | 4–6 tuần |
| [Phase 2](#phase-2--nền-tảng-ai--ml) | Nền tảng AI / ML | 4–6 tuần |
| [Phase 3](#phase-3--llm--prompt-engineering) | LLM & Prompt Engineering | 3–4 tuần |
| [Phase 4](#phase-4--rag-pipeline--vector-database) | RAG Pipeline & Vector Database | 4–6 tuần |
| [Phase 5](#phase-5--agentic-ai--multi-agent-systems) | Agentic AI & Multi-Agent Systems | 6–8 tuần |
| [Phase 6](#phase-6--devops--mlops--production-deployment) | DevOps / MLOps & Production | 4–6 tuần |
| [Phase 7](#phase-7--evaluation-monitoring--optimization) | Evaluation, Monitoring & Optimization | 3–4 tuần |
| [Phase 8](#phase-8--capstone-projects) | Capstone Projects | 4–8 tuần |

> ⏱️ **Tổng thời gian ước lượng:** 9–14 tháng (full-time study) hoặc 14–20 tháng (part-time)

---

## Phase 0 — Nền tảng lập trình & tư duy kỹ sư

> *"Không xây nhà trên cát — nắm vững nền tảng trước khi lên cao."*

### 🎯 Mục tiêu
- Viết code Python sạch, hiệu quả, có cấu trúc
- Hiểu cấu trúc dữ liệu & thuật toán cơ bản
- Sử dụng Git & command line thành thạo

### 📚 Kiến thức cần học

#### 1. Python cơ bản → trung cấp
```
Tuần 1–2: Cơ bản
├── Variables, data types, operators
├── Control flow (if/else, loops)
├── Functions, modules, packages
├── List comprehension, generators
├── File I/O, error handling (try/except)
└── OOP: class, inheritance, polymorphism, dunder methods

Tuần 3–4: Trung cấp
├── Decorators & context managers
├── Type hints & dataclasses
├── Virtual environments (venv, conda)
├── Package management (pip, poetry)
├── Unit testing (pytest)
└── Logging & debugging
```

#### 2. Cấu trúc dữ liệu & Thuật toán
```
├── Arrays, Linked Lists, Stacks, Queues
├── Hash Tables / Dictionaries
├── Trees, Graphs (cơ bản)
├── Sorting & Searching algorithms
├── Time/Space complexity (Big O)
└── LeetCode Easy–Medium (50–100 bài)
```

#### 3. Git & Command Line
```
├── git init, add, commit, push, pull
├── Branching, merging, rebasing
├── Pull Requests & Code Review workflow
├── .gitignore, README.md
├── Linux/macOS terminal basics
└── SSH keys, environment variables
```

### 📖 Tài liệu & Khóa học
| Loại | Tên | Link |
|------|-----|------|
| Course | Python for Everybody (freeCodeCamp) | [Link](https://www.freecodecamp.org/learn/scientific-computing-with-python/) |
| Course | CS50's Introduction to CS (Harvard) | [Link](https://cs50.harvard.edu/x/) |
| Book | Automate the Boring Stuff with Python | [Link](https://automatetheboringstuff.com/) |
| Book | Fluent Python (Luciano Ramalho) | O'Reilly |
| Practice | LeetCode, HackerRank | [LeetCode](https://leetcode.com/) |
| Tool | Git – Atlassian Tutorials | [Link](https://www.atlassian.com/git/tutorials) |

### ✅ Checkpoint – Phase 0
- [ ] Viết được CLI tool bằng Python (vd: task manager, file organizer)
- [ ] Giải được 50+ bài LeetCode Easy
- [ ] Có GitHub repo cá nhân với README và commit history sạch
- [ ] Viết code có type hints, docstrings, unit tests

---

## Phase 1 — Python nâng cao & Backend

> *"AI Engineer không chỉ train model – bạn cần biết build API, xử lý async, và viết code production-grade."*

### 🎯 Mục tiêu
- Xây dựng REST API với FastAPI
- Hiểu async/await, concurrency
- Kết nối database, xử lý data

### 📚 Kiến thức cần học

#### 1. Python nâng cao
```
├── Async/Await & asyncio
├── Threading vs Multiprocessing
├── Abstract classes (ABC)
├── Metaclasses (cơ bản)
├── Design Patterns (Factory, Singleton, Observer, Strategy)
├── Pydantic models & data validation
└── Working with JSON, YAML, TOML, .env files
```

#### 2. FastAPI (⭐ Ưu tiên cao)
```
├── Request/Response models (Pydantic)
├── Path, Query, Body parameters
├── Dependency Injection
├── Middleware & CORS
├── Authentication (OAuth2, JWT)
├── Background tasks
├── WebSocket support
├── File upload/download
├── Error handling & custom exceptions
└── API documentation (Swagger/OpenAPI)
```

#### 3. Database
```
├── SQL basics (PostgreSQL / MySQL)
├── SQLAlchemy ORM
├── Alembic migrations
├── Redis (caching, pub/sub)
├── MongoDB basics (NoSQL)
└── Connection pooling & optimization
```

#### 4. gRPC (Big plus)
```
├── Protocol Buffers (protobuf)
├── Unary & Streaming RPCs
├── Python gRPC server/client
└── So sánh REST vs gRPC
```

### 🔨 Bài tập thực hành
1. **URL Shortener API** – FastAPI + PostgreSQL + Redis cache
2. **Chat API** – FastAPI + WebSocket + JWT auth
3. **File Processing Service** – Upload → async processing → notify

### 📖 Tài liệu & Khóa học
| Loại | Tên | Link |
|------|-----|------|
| Docs | FastAPI Official Documentation | [Link](https://fastapi.tiangolo.com/) |
| Course | FastAPI – Full Course (freeCodeCamp) | YouTube |
| Book | Architecture Patterns with Python | O'Reilly |
| Docs | SQLAlchemy Documentation | [Link](https://docs.sqlalchemy.org/) |
| Docs | gRPC Python Quickstart | [Link](https://grpc.io/docs/languages/python/quickstart/) |

### ✅ Checkpoint – Phase 1
- [ ] Build được REST API hoàn chỉnh với FastAPI (CRUD + auth + docs)
- [ ] Hiểu async/await và biết khi nào dùng
- [ ] Deploy API lên local với Docker
- [ ] Viết integration tests cho API

---

## Phase 2 — Nền tảng AI / ML

> *"Hiểu ML không phải để train model từ đầu, mà để biết AI hoạt động thế nào khi bạn debug & tối ưu."*

### 🎯 Mục tiêu
- Hiểu ML pipeline: data → training → evaluation → deployment
- Nắm vững NLP fundamentals
- Hiểu deep learning & transformer architecture

### 📚 Kiến thức cần học

#### 1. Machine Learning cơ bản
```
├── Supervised vs Unsupervised vs Reinforcement Learning
├── Linear/Logistic Regression
├── Decision Trees, Random Forest
├── SVM, KNN
├── Evaluation metrics (Accuracy, Precision, Recall, F1, AUC)
├── Cross-validation, train/test split
├── Feature engineering
├── Scikit-learn library
└── Data processing: Pandas, NumPy
```

#### 2. Deep Learning
```
├── Neural Networks basics (forward/backprop)
├── CNNs (hiểu cơ bản)
├── RNNs → LSTM → Attention mechanism
├── ⭐ Transformer Architecture (chi tiết)
│   ├── Self-attention
│   ├── Multi-head attention
│   ├── Positional encoding
│   ├── Encoder-Decoder architecture
│   └── Layer normalization
├── PyTorch basics
├── Training loop, loss functions, optimizers
└── Transfer learning & fine-tuning
```

#### 3. NLP Fundamentals
```
├── Tokenization (BPE, WordPiece, SentencePiece)
├── Word embeddings (Word2Vec, GloVe, FastText)
├── Text classification, NER, Sentiment Analysis
├── Sequence-to-Sequence models
├── ⭐ BERT, GPT architecture hiểu rõ
├── Hugging Face Transformers library
└── Text preprocessing & cleaning
```

### 📖 Tài liệu & Khóa học
| Loại | Tên | Link |
|------|-----|------|
| Course | Andrew Ng – Machine Learning (Coursera) | [Link](https://www.coursera.org/learn/machine-learning) |
| Course | Fast.ai – Practical Deep Learning | [Link](https://course.fast.ai/) |
| Course | Stanford CS224N – NLP with Deep Learning | [Link](https://web.stanford.edu/class/cs224n/) |
| Paper | Attention Is All You Need | [Link](https://arxiv.org/abs/1706.03762) |
| Book | Deep Learning (Goodfellow et al.) | [Link](https://www.deeplearningbook.org/) |
| Library | Hugging Face Documentation | [Link](https://huggingface.co/docs) |

### ✅ Checkpoint – Phase 2
- [ ] Train & evaluate được 1 text classification model (Hugging Face)
- [ ] Giải thích được Transformer architecture bằng lời
- [ ] Dùng PyTorch fine-tune một pre-trained model
- [ ] Hiểu tokenization và ảnh hưởng đến performance

---

## Phase 3 — LLM & Prompt Engineering

> *"LLM là trái tim của hệ thống AI hiện đại – hiểu sâu cách chúng hoạt động và cách điều khiển chúng."*

### 🎯 Mục tiêu
- Hiểu sâu LLM: architecture, training, inference
- Master prompt engineering techniques
- Sử dụng OpenAI API, Anthropic API, open-source models

### 📚 Kiến thức cần học

#### 1. Large Language Models deep dive
```
├── GPT series: GPT-2 → GPT-3 → GPT-4
├── Claude (Anthropic), Gemini (Google), Llama (Meta)
├── Pre-training vs Fine-tuning vs RLHF/DPO
├── Context window & limitations
│   ├── Token limits (4K → 8K → 32K → 128K → 1M+)
│   ├── Lost-in-the-middle problem
│   └── Context window management strategies
├── Inference optimization
│   ├── Temperature, Top-p, Top-k sampling
│   ├── Beam search vs Greedy decoding
│   └── Stop sequences
├── Token economics & cost optimization
│   ├── Input vs Output token pricing
│   ├── Caching strategies
│   └── Model selection by task complexity
└── Open-source models (Llama, Mistral, Phi, Qwen)
```

#### 2. Prompt Engineering (⭐ Critical)
```
├── Zero-shot, Few-shot, Chain-of-Thought (CoT)
├── Role prompting & System prompts
├── Structured output (JSON mode)
├── Self-consistency & majority voting
├── Tree-of-Thought prompting
├── ReAct (Reasoning + Acting)
├── Prompt chaining & decomposition
├── Prompt injection defense
├── Meta-prompting
└── Evaluation & iteration methodology
```

#### 3. LLM APIs & SDKs
```
├── OpenAI Python SDK
│   ├── Chat completions
│   ├── Function calling / Tool use
│   ├── Streaming responses
│   ├── Embeddings API
│   └── Batch processing
├── Anthropic Claude SDK
├── Google Gemini SDK
├── LiteLLM (unified interface)
├── vLLM / Ollama (local inference)
└── Rate limiting, retry logic, error handling
```

### 🔨 Bài tập thực hành
1. **Prompt Library** – Tạo collection of prompts cho các task khác nhau, benchmark kết quả
2. **LLM-powered CLI Tool** – Summarizer / Translator / Code reviewer
3. **Multi-model comparison** – So sánh GPT-4 vs Claude vs Gemini trên cùng 1 task
4. **Structured Data Extractor** – Extract entities từ unstructured text → JSON

### 📖 Tài liệu
| Loại | Tên | Link |
|------|-----|------|
| Guide | OpenAI Prompt Engineering Guide | [Link](https://platform.openai.com/docs/guides/prompt-engineering) |
| Guide | Anthropic Prompt Engineering | [Link](https://docs.anthropic.com/claude/docs/prompt-engineering) |
| Course | DeepLearning.AI – ChatGPT Prompt Engineering | [Link](https://www.deeplearning.ai/short-courses/) |
| Paper | Chain-of-Thought Prompting | [Link](https://arxiv.org/abs/2201.11903) |
| Paper | ReAct: Synergizing Reasoning and Acting | [Link](https://arxiv.org/abs/2210.03629) |
| Tool | Ollama (run models locally) | [Link](https://ollama.com/) |

### ✅ Checkpoint – Phase 3
- [ ] Viết prompts đạt kết quả stable cho 5+ task types
- [ ] Sử dụng function calling / tool use API thành thạo
- [ ] Deploy 1 LLM app nhỏ (Streamlit/Gradio) với streaming
- [ ] Hiểu rõ token cost & biết chọn model phù hợp

---

## Phase 4 — RAG Pipeline & Vector Database

> *"RAG là nền tảng của Enterprise AI – lấy đúng thông tin, trả đúng câu trả lời."*

### 🎯 Mục tiêu
- Xây dựng end-to-end RAG pipeline
- Master vector databases
- Tối ưu retrieval accuracy

### 📚 Kiến thức cần học

#### 1. RAG (Retrieval-Augmented Generation) Architecture
```
                    ┌─────────────────────────────────────┐
                    │        RAG Pipeline Overview         │
                    └─────────────────────────────────────┘

 ┌──────────────┐    ┌──────────────┐    ┌──────────────┐    ┌──────────────┐
 │   Documents  │───▶│   Chunking   │───▶│  Embedding   │───▶│  Vector DB   │
 │  (PDF, Web,  │    │  & Parsing   │    │  Generation  │    │   Storage    │
 │  DB, API)    │    │              │    │              │    │              │
 └──────────────┘    └──────────────┘    └──────────────┘    └──────┬───────┘
                                                                    │
 ┌──────────────┐    ┌──────────────┐    ┌──────────────┐          │
 │   Response   │◀───│     LLM      │◀───│  Retrieved   │◀─────────┘
 │  Generation  │    │  Generation  │    │   Context    │   Query
 └──────────────┘    └──────────────┘    └──────────────┘
```

```
Ingestion Pipeline:
├── Document loaders (PDF, DOCX, HTML, CSV, DB)
├── Text parsing & extraction
├── Chunking strategies
│   ├── Fixed-size chunks
│   ├── Recursive character splitting
│   ├── Semantic chunking
│   ├── Document-aware chunking (headers, sections)
│   └── Agentic chunking
├── Metadata extraction & enrichment
├── Embedding models
│   ├── OpenAI text-embedding-3-small/large
│   ├── Cohere embed-v3
│   ├── sentence-transformers (open-source)
│   ├── BGE, E5, GTE series
│   └── Multilingual embeddings
└── Index building & optimization
```

#### 2. Retrieval Strategies (⭐ Critical)
```
├── Dense retrieval (vector similarity)
│   ├── Cosine similarity
│   ├── Dot product
│   ├── Euclidean distance
│   └── HNSW, IVF indexing
├── Sparse retrieval (BM25, TF-IDF)
├── ⭐ Hybrid retrieval (dense + sparse)
├── Reranking
│   ├── Cross-encoder reranking
│   ├── Cohere Rerank
│   ├── ColBERT
│   └── LLM-based reranking
├── Query transformation
│   ├── Query expansion
│   ├── HyDE (Hypothetical Document Embedding)
│   ├── Multi-query generation
│   └── Step-back prompting
├── Advanced techniques
│   ├── Parent-child retrieval
│   ├── Sentence window retrieval
│   ├── Auto-merging retrieval
│   ├── Knowledge Graph RAG (GraphRAG)
│   └── RAPTOR (Recursive Abstractive Processing)
└── Filtering & metadata-based retrieval
```

#### 3. Vector Databases (⭐ Must-have)
```
├── Pinecone
│   ├── Serverless & pod-based
│   ├── Namespaces, metadata filtering
│   └── Hybrid search
├── Weaviate
│   ├── Schema design
│   ├── Vectorizer modules
│   └── GraphQL API
├── Milvus / Zilliz
│   ├── Collection & partition design
│   ├── Index types (HNSW, IVF_FLAT, IVF_SQ8)
│   └── Search parameters
├── Qdrant
│   ├── Collection config
│   ├── Payload filtering
│   └── Multi-vector support
├── ChromaDB (prototyping)
├── pgvector (PostgreSQL extension)
└── Comparison & selection criteria
    ├── Performance benchmarks
    ├── Scalability
    ├── Cost
    ├── Hosted vs self-hosted
    └── Feature matrix
```

#### 4. Evaluation RAG (⭐ Critical)
```
├── Retrieval metrics
│   ├── Precision@k, Recall@k, MRR, NDCG
│   ├── Hit rate
│   └── Context relevancy
├── Generation metrics
│   ├── Faithfulness (hallucination detection)
│   ├── Answer relevancy
│   ├── Answer correctness
│   └── RAGAS framework
├── End-to-end evaluation
│   ├── Build evaluation dataset
│   ├── A/B testing
│   └── Human evaluation
└── Tools: RAGAS, DeepEval, LangSmith
```

### 🔨 Bài tập thực hành
1. **Basic RAG** – PDF Q&A chatbot (ChromaDB + OpenAI)
2. **Advanced RAG** – Hybrid search + reranking + metadata filtering
3. **Multi-source RAG** – Combine PDF + Database + API data
4. **Evaluation Pipeline** – RAGAS evaluation tự động cho RAG system
5. **Enterprise Search** – Full-text + vector search cho internal docs

### 📖 Tài liệu
| Loại | Tên | Link |
|------|-----|------|
| Course | DeepLearning.AI – Building & Evaluating Advanced RAG | [Link](https://www.deeplearning.ai/short-courses/) |
| Blog | LlamaIndex RAG techniques overview | [Link](https://docs.llamaindex.ai/) |
| Paper | Retrieval-Augmented Generation for Knowledge-Intensive Tasks | [Link](https://arxiv.org/abs/2005.11401) |
| Paper | RAPTOR: Recursive Abstractive Processing | [Link](https://arxiv.org/abs/2401.18059) |
| Tool | RAGAS evaluation framework | [Link](https://docs.ragas.io/) |
| Docs | Pinecone Documentation | [Link](https://docs.pinecone.io/) |
| Docs | Weaviate Documentation | [Link](https://weaviate.io/developers/weaviate) |
| Docs | Qdrant Documentation | [Link](https://qdrant.tech/documentation/) |

### ✅ Checkpoint – Phase 4
- [ ] Build RAG pipeline end-to-end với evaluation metrics
- [ ] So sánh được ít nhất 2 vector databases
- [ ] Implement hybrid search (dense + sparse + reranking)
- [ ] Đạt Faithfulness > 0.85, Answer Relevancy > 0.80 trên eval set

---

## Phase 5 — Agentic AI & Multi-Agent Systems

> *"Đây là phần CORE của job – xây dựng hệ thống AI tự chủ, phối hợp nhiều agents giải quyết bài toán business."*

### 🎯 Mục tiêu
- Thiết kế & build agentic AI systems
- Xây dựng multi-agent orchestration
- Tool use, API calling, function calling

### 📚 Kiến thức cần học

#### 1. AI Agent Fundamentals
```
                    ┌─────────────────────────────────────┐
                    │         Agent Architecture           │
                    └─────────────────────────────────────┘

                         ┌──────────────┐
                         │     LLM      │
                         │   (Brain)    │
                         └──────┬───────┘
                                │
                    ┌───────────┼───────────┐
                    │           │           │
              ┌─────▼────┐ ┌───▼────┐ ┌────▼─────┐
              │  Memory  │ │ Tools  │ │ Planning │
              │          │ │        │ │          │
              └──────────┘ └────────┘ └──────────┘

├── Agent = LLM + Memory + Tools + Planning
├── ReAct pattern (Reasoning + Acting)
├── Plan-and-Execute pattern
├── Reflexion (self-improvement)
├── Tool/Function calling
│   ├── OpenAI function calling
│   ├── Claude tool use
│   └── Custom tool definitions
├── Memory systems
│   ├── Short-term (conversation buffer)
│   ├── Long-term (vector store)
│   ├── Episodic memory
│   └── Working memory
└── Error handling & fallback strategies
```

#### 2. Agentic Frameworks
```
LangChain / LangGraph (⭐ Nên học đầu tiên)
├── Chains & LCEL (LangChain Expression Language)
├── Agents & AgentExecutor
├── Tools & Toolkits
├── LangGraph
│   ├── StateGraph
│   ├── Nodes & Edges
│   ├── Conditional routing
│   ├── Human-in-the-loop
│   ├── Persistence & checkpointing
│   └── Subgraphs
├── LangSmith (tracing & evaluation)
└── LangServe (deployment)

LlamaIndex
├── Data connectors & loaders
├── Index types (Vector, Summary, Tree, Knowledge Graph)
├── Query engines
├── Sub-question query engine
├── Agents & tools
└── Workflows

Custom Agent Framework
├── Khi nào build custom vs dùng framework
├── Minimal agent loop implementation
├── Tool registry pattern
├── State management
└── Error recovery & guardrails
```

#### 3. Multi-Agent Systems (⭐⭐ Key differentiator)
```
                    ┌─────────────────────────────────────┐
                    │    Multi-Agent Orchestration         │
                    └─────────────────────────────────────┘

              ┌──────────┐     ┌──────────┐
              │ Planner  │────▶│ Executor │
              │  Agent   │     │  Agent   │
              └──────────┘     └────┬─────┘
                                    │
                    ┌───────────────┼───────────────┐
                    │               │               │
              ┌─────▼────┐   ┌─────▼────┐   ┌─────▼────┐
              │ Research  │   │   Data   │   │  Report  │
              │  Agent   │   │  Agent   │   │  Agent   │
              └──────────┘   └──────────┘   └──────────┘

├── Orchestration patterns
│   ├── Sequential (pipeline)
│   ├── Parallel (fan-out/fan-in)
│   ├── Hierarchical (supervisor → workers)
│   ├── Debate / Consensus
│   └── Market-based (task bidding)
├── Communication protocols
│   ├── Shared state / Blackboard
│   ├── Message passing
│   └── Event-driven
├── Frameworks
│   ├── LangGraph (recommended)
│   ├── CrewAI
│   ├── AutoGen (Microsoft)
│   ├── Swarm (OpenAI)
│   └── Custom orchestration
├── Enterprise use cases
│   ├── Data analysis agent + Visualization agent
│   ├── Research agent + Summary agent + QA agent
│   ├── Customer service: Router → Domain experts
│   └── BI assistant: Query builder → Executor → Analyst
└── Guardrails & safety
    ├── Output validation
    ├── Token budget management
    ├── Timeout & circuit breakers
    ├── Human-in-the-loop checkpoints
    └── Sandboxed execution
```

#### 4. Tool Development
```
├── Database query tools (SQL generation & execution)
├── API calling tools (REST, GraphQL)
├── Web search tools
├── Calculator / Code interpreter
├── File system tools
├── Custom business logic tools
├── Tool selection & routing
└── Tool error handling & retries
```

### 🔨 Bài tập thực hành
1. **Simple ReAct Agent** – Agent + calculator + web search tools
2. **SQL Agent** – Natural language → SQL → Execute → Explain results
3. **Research Agent** – Multi-source research + summary generation
4. **Multi-Agent BI System** – Planner + Data Querier + Analyst + Visualizer
5. **Customer Service Bot** – Router agent → Specialist agents (billing, tech, general)

### 📖 Tài liệu
| Loại | Tên | Link |
|------|-----|------|
| Docs | LangGraph Documentation | [Link](https://langchain-ai.github.io/langgraph/) |
| Course | DeepLearning.AI – AI Agents in LangGraph | [Link](https://www.deeplearning.ai/short-courses/) |
| Course | DeepLearning.AI – Multi AI Agent Systems (CrewAI) | [Link](https://www.deeplearning.ai/short-courses/) |
| Paper | A Survey on LLM-based Autonomous Agents | [Link](https://arxiv.org/abs/2308.11432) |
| Docs | CrewAI Documentation | [Link](https://docs.crewai.com/) |
| Docs | AutoGen Documentation | [Link](https://microsoft.github.io/autogen/) |
| Blog | LangChain Blog – Agent architectures | [Link](https://blog.langchain.dev/) |

### ✅ Checkpoint – Phase 5
- [ ] Build được multi-agent system với 3+ specialized agents
- [ ] Implement tool calling cho database query + API calling
- [ ] Xử lý được edge cases (timeout, error, fallback)
- [ ] Deploy 1 agentic system nhỏ có real users test

---

## Phase 6 — DevOps / MLOps & Production Deployment

> *"AI chạy trên notebook thì ai cũng làm được – chạy production mới là giá trị thực."*

### 🎯 Mục tiêu
- Containerize & deploy AI services
- CI/CD pipeline cho AI applications
- Cloud deployment (AWS/GCP/Azure)

### 📚 Kiến thức cần học

#### 1. Docker (⭐ Must-have)
```
├── Dockerfile best practices
│   ├── Multi-stage builds
│   ├── Layer caching
│   ├── Security (non-root user)
│   └── .dockerignore
├── docker-compose
│   ├── Multi-service setup
│   ├── Networking
│   ├── Volumes & persistence
│   └── Environment variables
├── Container registries (ECR, GCR, Docker Hub)
└── Docker for ML/AI workloads
    ├── GPU support (nvidia-docker)
    ├── Large image optimization
    └── Model file management
```

#### 2. Kubernetes (Must-have)
```
├── Core concepts
│   ├── Pods, Deployments, Services
│   ├── ConfigMaps & Secrets
│   ├── Namespaces
│   ├── Ingress controllers
│   └── Health checks (liveness/readiness)
├── Scaling
│   ├── HPA (Horizontal Pod Autoscaler)
│   ├── VPA (Vertical Pod Autoscaler)
│   └── Resource requests & limits
├── Managed K8s
│   ├── AWS EKS
│   ├── GCP GKE
│   └── Azure AKS
└── Helm charts
```

#### 3. Cloud Services
```
AWS (phổ biến nhất)
├── EC2, ECS, EKS (compute)
├── S3 (storage)
├── SQS, SNS (messaging)
├── Lambda (serverless)
├── Bedrock (managed LLM)
├── SageMaker (ML platform)
├── CloudWatch (monitoring)
└── IAM, VPC (security/networking)

GCP
├── Cloud Run, GKE
├── Cloud Storage, BigQuery
├── Vertex AI
├── Pub/Sub
└── Cloud Functions

Azure
├── AKS, Azure Functions
├── Blob Storage
├── Azure OpenAI Service
├── Cognitive Services
└── Azure ML
```

#### 4. CI/CD
```
├── GitHub Actions
│   ├── Build & test workflow
│   ├── Docker build & push
│   ├── Deployment automation
│   └── Environment secrets
├── Testing in pipeline
│   ├── Unit tests
│   ├── Integration tests
│   ├── Load testing
│   └── Model evaluation tests
└── GitOps (ArgoCD basics)
```

#### 5. MLOps
```
├── Model versioning (MLflow, Weights & Biases)
├── Experiment tracking
├── Model registry
├── Feature stores (basics)
├── Data versioning (DVC)
├── Model serving
│   ├── FastAPI + Uvicorn
│   ├── vLLM (LLM serving)
│   ├── TGI (Text Generation Inference)
│   ├── Triton Inference Server
│   └── BentoML
└── A/B testing for models
```

### 🔨 Bài tập thực hành
1. **Dockerize RAG App** – Multi-container: API + Vector DB + Redis
2. **K8s Deployment** – Deploy AI service lên minikube/kind
3. **CI/CD Pipeline** – GitHub Actions: test → build → deploy
4. **Cloud Deployment** – Deploy lên AWS ECS hoặc GCP Cloud Run
5. **Load Testing** – Locust/k6 test cho AI API endpoint

### 📖 Tài liệu
| Loại | Tên | Link |
|------|-----|------|
| Course | Docker & Kubernetes (TechWorld with Nana) | YouTube |
| Course | AWS Cloud Practitioner | [Link](https://aws.amazon.com/training/) |
| Docs | Kubernetes Official Docs | [Link](https://kubernetes.io/docs/home/) |
| Book | Designing Machine Learning Systems (Chip Huyen) | O'Reilly |
| Tool | MLflow Documentation | [Link](https://mlflow.org/docs/latest/) |
| Tool | GitHub Actions Docs | [Link](https://docs.github.com/en/actions) |

### ✅ Checkpoint – Phase 6
- [ ] Dockerize được full AI application (multi-container)
- [ ] Deploy lên K8s cluster (minikube hoặc cloud managed)
- [ ] Setup CI/CD pipeline hoàn chỉnh
- [ ] Đạt 1 AWS/GCP certification (Cloud Practitioner hoặc tương đương)

---

## Phase 7 — Evaluation, Monitoring & Optimization

> *"Production AI cần monitoring liên tục – hallucination, model drift, latency spikes đều là kẻ thù."*

### 🎯 Mục tiêu
- Build evaluation framework cho LLM/RAG systems
- Monitor model quality & performance
- Optimize latency, cost, accuracy

### 📚 Kiến thức cần học

#### 1. LLM Evaluation
```
├── Automated evaluation
│   ├── LLM-as-a-Judge
│   ├── Reference-based metrics (BLEU, ROUGE, BERTScore)
│   ├── Reference-free metrics
│   ├── Task-specific metrics
│   └── Rubric-based evaluation
├── Hallucination detection
│   ├── Factual consistency checking
│   ├── Source attribution
│   ├── Self-consistency checks
│   ├── NLI-based detection
│   └── Guardrails (NeMo Guardrails, Guardrails AI)
├── Safety evaluation
│   ├── Toxicity detection
│   ├── Bias testing
│   ├── Prompt injection testing
│   └── Red teaming
└── Evaluation tools
    ├── RAGAS
    ├── DeepEval
    ├── LangSmith
    ├── Phoenix (Arize)
    └── Custom eval pipelines
```

#### 2. Monitoring & Observability
```
├── LLM-specific monitoring
│   ├── Latency (P50, P95, P99)
│   ├── Token usage & costs
│   ├── Error rates & types
│   ├── Response quality scores
│   └── User feedback tracking
├── Infrastructure monitoring
│   ├── Prometheus + Grafana
│   ├── Application logs (ELK stack)
│   ├── Distributed tracing (Jaeger, OpenTelemetry)
│   └── Alert setup
├── Model drift detection
│   ├── Input distribution shift
│   ├── Output quality degradation
│   ├── Embedding drift
│   └── Response pattern changes
├── LLM observability tools
│   ├── LangSmith
│   ├── LangFuse
│   ├── Phoenix (Arize)
│   ├── Helicone
│   └── Weights & Biases (Traces)
└── Dashboard & reporting
```

#### 3. Performance Optimization (⭐ Mindset requirement)
```
├── Latency optimization
│   ├── Streaming responses
│   ├── Caching strategies
│   │   ├── Semantic caching
│   │   ├── Exact match caching
│   │   └── Prompt caching (Anthropic)
│   ├── Async processing
│   ├── Batch requests
│   ├── Model selection (smaller models for simpler tasks)
│   └── Connection pooling
├── Token cost optimization
│   ├── Prompt compression
│   ├── Context windowing
│   ├── Selective retrieval
│   ├── Model routing (cheap → expensive)
│   └── Output token limiting
├── Retrieval accuracy optimization
│   ├── Chunk size tuning
│   ├── Embedding model selection
│   ├── Reranking calibration
│   ├── Query preprocessing
│   └── Feedback loops
└── Infrastructure optimization
    ├── Auto-scaling policies
    ├── GPU optimization
    ├── Request queuing
    └── Load balancing
```

### 🔨 Bài tập thực hành
1. **Eval Pipeline** – Build automated eval cho RAG system (RAGAS + custom metrics)
2. **Monitoring Dashboard** – LangFuse + Grafana cho LLM monitoring
3. **Hallucination Detector** – Build custom hallucination detection pipeline
4. **Performance Benchmark** – Đo & tối ưu latency, cost cho AI API
5. **A/B Testing** – Compare 2 RAG configurations on production data

### ✅ Checkpoint – Phase 7
- [ ] Build automated evaluation pipeline (RAGAS / DeepEval)
- [ ] Setup monitoring dashboard cho LLM application
- [ ] Giảm latency P95 xuống < 3s cho RAG query
- [ ] Implement semantic caching, tiết kiệm 30%+ token cost

---

## Phase 8 — Capstone Projects

> *"Portfolio thực tế là bằng chứng mạnh nhất – hãy build sản phẩm mà Vinsmart Future đang cần."*

### 🎯 Mục tiêu
- Build 2–3 production-grade projects aligned với JD
- Demo full stack: RAG + Agents + Deploy + Monitor

---

### 🏆 Project 1: Enterprise Search Engine
*Liên quan đến: Enterprise Search product*

```
Mô tả:
Xây dựng hệ thống tìm kiếm nội bộ doanh nghiệp, cho phép nhân viên
search across documents (PDF, Word, Confluence, Notion) bằng ngôn ngữ
tự nhiên.

Tech Stack:
├── FastAPI backend
├── Document ingestion pipeline (PDF, DOCX, HTML)
├── Hybrid search (dense + BM25)
├── Reranking (cross-encoder)
├── Weaviate / Qdrant vector DB
├── PostgreSQL (metadata)
├── Redis (caching)
├── React frontend (basic)
├── Docker + docker-compose
├── LangSmith monitoring
└── RAGAS evaluation

Features:
├── Multi-format document ingestion
├── Natural language search
├── Metadata filtering (date, author, type)
├── Highlighted relevant passages
├── Follow-up questions
├── Search analytics dashboard
└── Feedback collection
```

### 🏆 Project 2: Agentic BI Assistant
*Liên quan đến: Agentic BI product*

```
Mô tả:
AI assistant giúp business users query data, tạo báo cáo, visualize
insights mà không cần biết SQL.

Tech Stack:
├── Multi-agent system (LangGraph)
│   ├── Router Agent (phân loại intent)
│   ├── SQL Agent (generate & execute queries)
│   ├── Analysis Agent (interpret results)
│   └── Visualization Agent (create charts)
├── FastAPI + WebSocket
├── PostgreSQL (business data)
├── Redis (session management)
├── Streamlit / Gradio frontend
├── Docker + K8s deployment
└── Monitoring & evaluation pipeline

Features:
├── Natural language to SQL (with safety guardrails)
├── Auto-generated charts & tables
├── Conversational follow-ups
├── Data source switching
├── Query explanation
├── Export results (CSV, PDF)
└── Audit logging
```

### 🏆 Project 3: Intelligent Customer Service Assistant
*Liên quan đến: Customer Service Assistant product*

```
Mô tả:
AI-powered customer service system với knowledge base tự động,
escalation rules, và multi-language support.

Tech Stack:
├── Multi-agent architecture
│   ├── Intent Classifier Agent
│   ├── Knowledge Base Agent (RAG)
│   ├── Action Agent (process refunds, update orders)
│   ├── Escalation Agent
│   └── Supervisor Agent
├── FastAPI + WebSocket
├── RAG pipeline (FAQ + product docs)
├── Vector DB (Pinecone / Qdrant)
├── PostgreSQL (customer data, tickets)
├── Redis (session, cache)
├── Docker + cloud deployment
└── Full monitoring stack

Features:
├── Multi-turn conversation
├── Automatic knowledge retrieval
├── Action execution (API calls to business systems)
├── Smart escalation to human agents
├── Sentiment detection
├── Conversation history & analytics
├── Hallucination guardrails
└── Multi-language support
```

### ✅ Checkpoint – Phase 8
- [ ] Complete ít nhất 2/3 projects
- [ ] Deploy 1 project lên cloud với monitoring
- [ ] Có demo video & documentation đầy đủ
- [ ] Code sạch, có tests, CI/CD pipeline

---

## 📅 Kế hoạch học tập chi tiết

### Daily Schedule (Full-time study)
```
08:00–10:00  📖 Học theory (đọc docs, xem video, đọc paper)
10:00–10:15  ☕ Break
10:15–12:30  💻 Hands-on coding (bài tập, mini projects)
12:30–13:30  🍽️ Lunch
13:30–16:00  🔨 Project work (capstone hoặc practice projects)
16:00–16:15  ☕ Break
16:15–17:30  📝 Review & notes (ghi chú, commit code, viết blog)
17:30–18:00  🔍 Community (đọc blogs, Reddit, Discord, Twitter/X)
```

### Weekly Structure
```
Mon–Thu:  Core learning & practice
Friday:   Review tuần, plan tuần sau, contribute open source
Saturday: Deep dive vào 1 topic khó hoặc đọc papers
Sunday:   Rest / light reading / tech blogs
```

### Monthly Milestones
| Tháng | Mục tiêu chính |
|-------|----------------|
| 1–2 | Python + Git thành thạo, 100 LeetCode solved |
| 3–4 | FastAPI production-ready, Docker basics |
| 5–6 | ML/DL foundations, Hugging Face, Transformer hiểu rõ |
| 7 | LLM APIs + Prompt Engineering master |
| 8–9 | RAG pipeline production-grade |
| 10–11 | Agentic AI + Multi-agent systems |
| 12 | DevOps/MLOps + Cloud deployment |
| 13 | Monitoring + Optimization |
| 14+ | Capstone projects + Job preparation |

---

## 🛠️ Công cụ & Môi trường cần setup

### Development Environment
```
Code Editor:     VS Code + extensions (Python, GitLens, Docker, Jupyter)
Terminal:        Windows Terminal + WSL2 (Ubuntu)
Python:          3.11+ (pyenv hoặc conda)
Package Manager: Poetry hoặc pip + venv
Notebook:        Jupyter Lab (chỉ để experiment)
```

### AI/ML Stack
```
LLM APIs:       OpenAI, Anthropic, Google (free tiers)
Local LLM:      Ollama + Llama 3, Mistral, Phi
Vector DB:      ChromaDB (local) → Qdrant/Weaviate (production)
Embedding:      sentence-transformers (local) + OpenAI
Framework:      LangChain + LangGraph → LlamaIndex
Eval:           RAGAS, DeepEval, LangSmith
```

### Infra & DevOps
```
Container:      Docker Desktop
Orchestration:  minikube / kind (local K8s)
Cloud:          AWS Free Tier / GCP Free Tier
CI/CD:          GitHub Actions
Monitoring:     LangFuse (self-hosted) + Grafana
```

### Chi phí ước tính
```
├── OpenAI API:     $5–20/tháng (development)
├── Cloud compute:  $0–50/tháng (free tier + lab)
├── Vector DB:      $0 (free tier hoặc self-hosted)
├── Courses:        $0–50/tháng (nhiều course miễn phí)
├── Books:          $50–100 (one-time)
└── Total:          ~$20–100/tháng
```

---

## 📚 Danh sách tài liệu tổng hợp

### Must-Read Books
1. **Fluent Python** – Luciano Ramalho
2. **Designing Machine Learning Systems** – Chip Huyen
3. **Building LLM Apps** – Valentina Alto
4. **Natural Language Processing with Transformers** – Lewis Tunstall et al.

### Must-Watch Courses (Free)
1. [DeepLearning.AI Short Courses](https://www.deeplearning.ai/short-courses/) – RAG, Agents, LangChain, etc.
2. [Stanford CS224N](https://web.stanford.edu/class/cs224n/) – NLP with Deep Learning
3. [Fast.ai](https://course.fast.ai/) – Practical Deep Learning
4. [Andrej Karpathy – Neural Networks: Zero to Hero](https://www.youtube.com/playlist?list=PLAqhIrjkxbuWI23v9cThsA9GvCAUhRvKZ)
5. [freeCodeCamp](https://www.freecodecamp.org/) – Python, APIs, Docker

### Must-Follow Resources
- **Blogs:** LangChain Blog, LlamaIndex Blog, Chip Huyen's Blog
- **Reddit:** r/MachineLearning, r/LocalLLaMA, r/LangChain
- **YouTube:** AI Jason, James Briggs, Sam Witteveen
- **Twitter/X:** @hwchase17, @jerryjliu0, @kaboroevich, @chiphuyen
- **Newsletter:** The Batch (Andrew Ng), AI Tidbits

---

## 🎯 Chuẩn bị phỏng vấn

### Các câu hỏi thường gặp

#### Technical Questions
```
1. RAG & Retrieval
   - Giải thích RAG pipeline end-to-end?
   - Chunking strategies nào bạn đã dùng? Trade-offs?
   - Hybrid search hoạt động thế nào?
   - Làm sao xử lý khi retrieval quality thấp?
   - So sánh các vector databases?

2. LLM & Prompt Engineering
   - Context window là gì? Ảnh hưởng thế nào?
   - Chain-of-Thought prompting hoạt động ra sao?
   - Làm sao giảm hallucination?
   - Function calling hoạt động thế nào?
   - Khi nào dùng GPT-4 vs GPT-3.5 vs open-source?

3. Agentic AI
   - Agent architecture design bạn prefer?
   - Multi-agent communication patterns?
   - Làm sao handle infinite loops trong agents?
   - Error handling trong agentic systems?
   - Guardrails nào bạn implement?

4. Production & Optimization
   - Latency optimization strategies?
   - Token cost giảm thế nào?
   - Monitoring metrics quan trọng nhất?
   - Cách detect & handle model drift?
   - CI/CD pipeline cho AI app?

5. System Design
   - Design enterprise search system cho 10K docs?
   - Design multi-agent BI assistant?
   - How would you handle 1000 concurrent RAG queries?
   - Design customer service bot with escalation?
```

#### Behavioral Questions
```
1. Kể về 1 lần bạn debug production AI issue?
2. Project AI nào bạn tự hào nhất? Tại sao?
3. Bạn học AI technology mới thế nào?
4. Bạn xử lý disagreement về technical approach thế nào?
5. Edge case khó nhất bạn gặp khi build AI system?
```

### Portfolio Preparation
```
├── GitHub profile (clean, well-documented repos)
├── 2–3 capstone projects (deployed, with README)
├── Blog posts / Technical writing (Medium, dev.to)
├── Demo videos (Loom / YouTube)
├── Resume (1 page, highlight AI/production experience)
└── LinkedIn (updated, relevant keywords)
```

---

## 💡 Tips quan trọng

### ⚡ Tăng tốc học tập
1. **Learn by building** – Đừng chỉ xem video, hãy build thật
2. **80/20 rule** – 20% theory + 80% practice
3. **Teach to learn** – Viết blog / giải thích cho người khác
4. **Read source code** – Đọc code của LangChain, LlamaIndex
5. **Join communities** – Discord channels, local meetups

### ⚠️ Những sai lầm phổ biến
1. ❌ Chỉ chạy notebook, không build production system
2. ❌ Học quá nhiều framework, không đi sâu vào 1 cái
3. ❌ Bỏ qua DevOps/deployment skills
4. ❌ Không có evaluation & monitoring
5. ❌ Không document code & projects

### 🎯 Chiến lược apply job
1. **Timing:** Apply khi hoàn thành Phase 5–6 (đủ core skills)
2. **Portfolio > Certificate:** Projects thực tế quan trọng hơn certificates
3. **Networking:** Connect với AI engineers tại Vingroup trên LinkedIn
4. **Open source:** Contribute to LangChain / LlamaIndex / RAG projects
5. **Continuous learning:** AI thay đổi nhanh – luôn cập nhật

---

> **🔥 Remember:** Vinsmart Future tìm người "thích xây hệ thống AI thật, chạy production thật." Hãy chứng minh điều đó qua projects và portfolio của bạn!

---

*Cập nhật lần cuối: Tháng 3/2026*
*Tạo bởi: AI Assistant cho lộ trình AI Engineer tại Vinsmart Future*
