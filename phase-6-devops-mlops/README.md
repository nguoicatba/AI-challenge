# Phase 6 — DevOps / MLOps & Production Deployment

> ⏱️ **Thời gian:** 4–6 tuần | 📊 **Độ khó:** ⭐⭐⭐ Advanced

---

## 🎯 Mục tiêu Phase này

Sau khi hoàn thành Phase 6, bạn sẽ:
- ✅ Containerize AI applications với Docker (multi-stage builds)
- ✅ Deploy lên Kubernetes (pods, services, scaling)
- ✅ CI/CD pipeline với GitHub Actions
- ✅ Cloud deployment (AWS/GCP)

---

## 📘 Tuần 1–2: Docker Production-grade

### Multi-stage Dockerfile cho AI App
```dockerfile
# === STAGE 1: Builder ===
FROM python:3.11-slim as builder

WORKDIR /app

# System deps
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Python deps (cached layer)
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# === STAGE 2: Runtime ===
FROM python:3.11-slim as runtime

WORKDIR /app

# Copy installed packages from builder
COPY --from=builder /install /usr/local

# Copy source code
COPY app/ app/

# Security: non-root user
RUN useradd --create-home --shell /bin/bash appuser
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=10s --retries=3 \
    CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:8000/health')"

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]
```

### Docker Compose cho full AI stack
```yaml
# docker-compose.yml
version: "3.8"

services:
  # ===== API Server =====
  api:
    build:
      context: .
      dockerfile: Dockerfile
    ports:
      - "8000:8000"
    environment:
      - DATABASE_URL=postgresql+asyncpg://user:pass@postgres:5432/aidb
      - REDIS_URL=redis://redis:6379
      - QDRANT_URL=http://qdrant:6333
      - OPENAI_API_KEY=${OPENAI_API_KEY}
    depends_on:
      postgres:
        condition: service_healthy
      redis:
        condition: service_started
      qdrant:
        condition: service_started
    restart: unless-stopped
    deploy:
      resources:
        limits:
          memory: 2G
          cpus: "2"

  # ===== Vector Database =====
  qdrant:
    image: qdrant/qdrant:latest
    ports:
      - "6333:6333"
    volumes:
      - qdrant_data:/qdrant/storage
    environment:
      - QDRANT__SERVICE__GRPC_PORT=6334

  # ===== PostgreSQL =====
  postgres:
    image: postgres:16-alpine
    environment:
      POSTGRES_DB: aidb
      POSTGRES_USER: user
      POSTGRES_PASSWORD: pass
    volumes:
      - pg_data:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d aidb"]
      interval: 5s
      timeout: 5s
      retries: 5

  # ===== Redis =====
  redis:
    image: redis:7-alpine
    command: redis-server --maxmemory 256mb --maxmemory-policy allkeys-lru
    volumes:
      - redis_data:/data

  # ===== Monitoring =====
  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml

  grafana:
    image: grafana/grafana:latest
    ports:
      - "3000:3000"
    environment:
      - GF_SECURITY_ADMIN_PASSWORD=admin

volumes:
  qdrant_data:
  pg_data:
  redis_data:
```

```bash
# Commands thường dùng
docker-compose up -d                    # Start all
docker-compose logs -f api              # Follow logs
docker-compose exec api bash            # Enter container
docker-compose down -v                  # Stop + remove volumes
docker system prune -a                  # Clean up
docker stats                            # Monitor resource usage
```

---

## 📘 Tuần 3: Kubernetes

### Core Concepts
```yaml
# === DEPLOYMENT (app/k8s/deployment.yaml) ===
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ai-api
  labels:
    app: ai-api
spec:
  replicas: 3
  selector:
    matchLabels:
      app: ai-api
  template:
    metadata:
      labels:
        app: ai-api
    spec:
      containers:
      - name: ai-api
        image: myregistry/ai-api:v1.0
        ports:
        - containerPort: 8000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: ai-secrets
              key: database-url
        - name: OPENAI_API_KEY
          valueFrom:
            secretKeyRef:
              name: ai-secrets
              key: openai-api-key
        resources:
          requests:
            cpu: "500m"
            memory: "512Mi"
          limits:
            cpu: "2"
            memory: "2Gi"
        livenessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        readinessProbe:
          httpGet:
            path: /health
            port: 8000
          initialDelaySeconds: 5
          periodSeconds: 5

---
# === SERVICE ===
apiVersion: v1
kind: Service
metadata:
  name: ai-api-service
spec:
  selector:
    app: ai-api
  ports:
  - port: 80
    targetPort: 8000
  type: ClusterIP

---
# === INGRESS ===
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: ai-api-ingress
  annotations:
    nginx.ingress.kubernetes.io/rate-limit: "100"
spec:
  rules:
  - host: api.mycompany.com
    http:
      paths:
      - path: /
        pathType: Prefix
        backend:
          service:
            name: ai-api-service
            port:
              number: 80

---
# === HPA (Auto-scaling) ===
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: ai-api-hpa
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: ai-api
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        type: Utilization
        averageUtilization: 70
```

```bash
# K8s local setup
# minikube start
# kubectl apply -f k8s/

# Common commands
kubectl get pods                         # List pods
kubectl get services                     # List services
kubectl logs -f deployment/ai-api        # Pod logs
kubectl describe pod <pod-name>          # Pod details
kubectl scale deployment ai-api --replicas=5  # Manual scale
kubectl exec -it <pod-name> -- bash      # Enter pod
kubectl port-forward service/ai-api 8000:80   # Local access
```

---

## 📘 Tuần 4: CI/CD & Cloud

### GitHub Actions CI/CD
```yaml
# .github/workflows/deploy.yml
name: Build, Test & Deploy

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

env:
  REGISTRY: ghcr.io
  IMAGE_NAME: ${{ github.repository }}

jobs:
  # === TEST ===
  test:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v4
    
    - name: Set up Python
      uses: actions/setup-python@v5
      with:
        python-version: "3.11"
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
        pip install pytest pytest-cov pytest-asyncio
    
    - name: Run tests
      run: pytest tests/ -v --cov=app --cov-report=xml
      env:
        DATABASE_URL: sqlite+aiosqlite:///test.db
    
    - name: Upload coverage
      uses: codecov/codecov-action@v3
      with:
        file: ./coverage.xml

  # === BUILD & PUSH ===
  build:
    needs: test
    runs-on: ubuntu-latest
    if: github.event_name == 'push'
    permissions:
      contents: read
      packages: write
    steps:
    - uses: actions/checkout@v4
    
    - name: Login to Container Registry
      uses: docker/login-action@v3
      with:
        registry: ${{ env.REGISTRY }}
        username: ${{ github.actor }}
        password: ${{ secrets.GITHUB_TOKEN }}
    
    - name: Build and push
      uses: docker/build-push-action@v5
      with:
        push: true
        tags: |
          ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:latest
          ${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ github.sha }}
        cache-from: type=gha
        cache-to: type=gha,mode=max

  # === DEPLOY ===
  deploy:
    needs: build
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    steps:
    - name: Deploy to production
      run: |
        # Update K8s deployment with new image
        kubectl set image deployment/ai-api \
          ai-api=${{ env.REGISTRY }}/${{ env.IMAGE_NAME }}:${{ github.sha }}
```

### AWS Deployment (ECS/Fargate)
```python
"""
AWS Architecture cho AI Service:

┌─────────────────────────────────────────────┐
│                   AWS VPC                    │
│                                              │
│  ┌──────────┐    ┌──────────────────────┐   │
│  │ ALB      │───▶│ ECS Fargate          │   │
│  │(load bal)│    │ ┌───┐ ┌───┐ ┌───┐   │   │
│  └──────────┘    │ │Pod│ │Pod│ │Pod│   │   │
│                  │ └───┘ └───┘ └───┘   │   │
│                  └──────────────────────┘   │
│                           │                  │
│              ┌────────────┼────────────┐    │
│              │            │            │    │
│         ┌────▼───┐  ┌────▼───┐  ┌────▼──┐ │
│         │ RDS    │  │ElastiC │  │ S3    │ │
│         │(Postgres│  │(Redis) │  │(files)│ │
│         └────────┘  └────────┘  └───────┘ │
│                                             │
│         ┌────────┐  ┌────────┐             │
│         │Bedrock │  │CloudW. │             │
│         │(LLM)   │  │(logs)  │             │
│         └────────┘  └────────┘             │
└─────────────────────────────────────────────┘
"""
```

---

## 📝 Bài tập Phase 6

1. **Dockerize RAG App** – Multi-container: API + Qdrant + PostgreSQL + Redis
2. **K8s Deployment** – Deploy lên minikube với HPA
3. **CI/CD Pipeline** – GitHub Actions: lint → test → build → deploy
4. **Cloud Deploy** – Deploy 1 service lên AWS ECS hoặc GCP Cloud Run
5. **Load Test** – Locust test cho AI API (target: 100 req/s P95 < 3s)

---

## 🏁 Checklist hoàn thành Phase 6

- [ ] Dockerfile: multi-stage, non-root, health check
- [ ] Docker Compose: multi-service AI stack
- [ ] Kubernetes: Deployment, Service, Ingress, HPA
- [ ] CI/CD: GitHub Actions (test → build → deploy)
- [ ] Cloud: Deploy lên AWS/GCP (ít nhất 1)
- [ ] Load testing & performance benchmarks
- [ ] Secrets management (k8s secrets / env vars)

---

## ➡️ Tiếp theo: [Phase 7 — Evaluation, Monitoring & Optimization](../phase-7-evaluation-monitoring/README.md)
