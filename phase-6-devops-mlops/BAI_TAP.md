# 📝 Phase 6 — Bài tập chi tiết

> Docker, Kubernetes, CI/CD, Cloud Deployment

---

## Bài 1: Dockerize RAG Application
**Mục tiêu:** Docker multi-container cho AI app

```dockerfile
# === YÊU CẦU ===
# Dockerize RAG app từ Phase 4 với docker-compose
#
# Services:
# 1. api      — FastAPI server (build from Dockerfile)
# 2. qdrant   — Vector database (official image)
# 3. postgres — Metadata storage (official image)
# 4. redis    — Caching layer (official image)
#
# Dockerfile requirements:
# ✅ Multi-stage build (builder + runtime)
# ✅ Non-root user
# ✅ Health check
# ✅ .dockerignore (venv, __pycache__, .git, ...)
# ✅ Layer caching optimization (copy requirements first)
#
# docker-compose requirements:
# ✅ Environment variables (.env file)
# ✅ Named volumes (persistent data)
# ✅ Depends_on with health checks
# ✅ Resource limits (memory, CPU)
# ✅ Restart policy
#
# Verification:
# - docker-compose up -d
# - curl http://localhost:8000/health → {"status":"ok"}
# - curl -X POST http://localhost:8000/query -d '{"q":"test"}'
# - docker-compose logs api
# - docker stats (check memory usage)

# === CẤU TRÚC ===
# rag-docker/
# ├── app/
# │   ├── main.py
# │   └── ...
# ├── Dockerfile
# ├── docker-compose.yml
# ├── .dockerignore
# ├── .env.example
# ├── requirements.txt
# └── README.md
```

---

## Bài 2: Kubernetes Deployment
**Mục tiêu:** Deploy AI service lên K8s

```yaml
# === YÊU CẦU ===
# Deploy FastAPI AI service lên minikube
#
# Files cần tạo:
# 1. deployment.yaml — 3 replicas, resource limits, health checks
# 2. service.yaml — ClusterIP service
# 3. configmap.yaml — non-sensitive config
# 4. secret.yaml — API keys, DB passwords
# 5. hpa.yaml — auto-scale 2→10 pods based on CPU
# 6. ingress.yaml — expose qua domain (optional)
#
# Steps:
# 1. minikube start
# 2. Build Docker image: minikube image build -t ai-api:v1 .
# 3. kubectl apply -f k8s/
# 4. kubectl get pods (verify 3 pods running)
# 5. kubectl port-forward service/ai-api 8000:80
# 6. Test API endpoints
# 7. Load test → watch HPA scale up
#
# Verification:
# - All 3 pods Running
# - Health checks passing
# - HPA responding to load
# - Secrets mounted correctly

# === CẤU TRÚC ===
# k8s/
# ├── deployment.yaml
# ├── service.yaml
# ├── configmap.yaml
# ├── secret.yaml
# └── hpa.yaml
```

---

## Bài 3: CI/CD Pipeline
**Mục tiêu:** GitHub Actions cho AI project

```yaml
# === YÊU CẦU ===
# Tạo GitHub Actions workflow:
#
# Trigger: push to main, pull request to main
#
# Jobs:
# 1. lint (parallel)
#    - ruff check
#    - mypy type checking
#
# 2. test (parallel)
#    - pytest with coverage
#    - Upload coverage report
#
# 3. build (after lint + test pass)
#    - Docker build
#    - Push to GitHub Container Registry
#    - Tag: latest + commit SHA
#
# 4. deploy (after build, only on main)
#    - (Giả lập) Echo deploy commands
#
# Bonus:
# - Cache pip dependencies
# - Matrix test (Python 3.11, 3.12)
# - Slack/Discord notification on failure

# === CẤU TRÚC ===
# .github/
# └── workflows/
#     └── ci-cd.yml
```

---

## Bài 4: Load Testing
**Mục tiêu:** Performance benchmark cho AI API

```python
# === YÊU CẦU ===
# Load test AI API endpoint dùng locust hoặc script tự viết
#
# Test scenarios:
# 1. Ramp up: 1 → 50 users over 2 minutes
# 2. Sustained: 50 users for 5 minutes
# 3. Spike: 100 users for 1 minute
#
# Metrics to collect:
# - Requests per second (RPS)
# - Response time: P50, P95, P99
# - Error rate
# - CPU/Memory usage
#
# Targets:
# - P95 latency < 3 seconds
# - Error rate < 1%
# - Throughput > 10 RPS
#
# Output: performance_report.md with results

# pip install locust
# locust -f loadtest.py --host http://localhost:8000

# === locust file mẫu ===
# from locust import HttpUser, task, between
#
# class AIUser(HttpUser):
#     wait_time = between(1, 3)
#     
#     @task(3)
#     def search(self):
#         self.client.post("/query", json={"q": "test question"})
#     
#     @task(1)
#     def health(self):
#         self.client.get("/health")
```

---

## 🏁 Tổng kết Phase 6

| # | Bài tập | Độ khó | Kỹ năng |
|---|---------|--------|---------|
| 1 | **Dockerize RAG App** | ⭐⭐⭐ | Docker, compose |
| 2 | K8s Deployment | ⭐⭐⭐ | Kubernetes, minikube |
| 3 | CI/CD Pipeline | ⭐⭐ | GitHub Actions |
| 4 | Load Testing | ⭐⭐ | Performance testing |

> ✅ **Hoàn thành ≥ 3/4 bài** → Sẵn sàng chuyển sang Phase 7!
