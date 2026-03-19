# Phase 2 — Nền tảng AI / ML

> ⏱️ **Thời gian:** 4–6 tuần | 📊 **Độ khó:** ⭐⭐ Intermediate

---

## 🎯 Mục tiêu Phase này

Sau khi hoàn thành Phase 2, bạn sẽ:
- ✅ Hiểu ML pipeline: data → training → evaluation → deployment
- ✅ Nắm vững NLP fundamentals & Transformer architecture
- ✅ Fine-tune Pre-trained models với Hugging Face
- ✅ Viết training loop PyTorch từ đầu

---

## 📘 Tuần 1: Data Processing & ML cơ bản

### Data Processing với Pandas & NumPy
```python
import pandas as pd
import numpy as np

# === NUMPY ===
# Tạo arrays
arr = np.array([1, 2, 3, 4, 5])
matrix = np.random.randn(3, 4)        # 3x4 matrix, random normal
zeros = np.zeros((3, 3))
ones = np.ones((2, 5))

# Operations (vectorized — nhanh hơn loop rất nhiều)
arr * 2                # [2, 4, 6, 8, 10]
np.dot(matrix, matrix.T)   # Matrix multiplication
np.mean(arr), np.std(arr), np.max(arr)

# Indexing & slicing
matrix[0, :]          # Row 0
matrix[:, 1]          # Column 1
matrix[matrix > 0]    # Boolean indexing

# === PANDAS ===
# Đọc data
df = pd.read_csv("data.csv")
df = pd.read_json("data.json")
df = pd.read_excel("data.xlsx")

# Khám phá data
df.head(10)           # 10 dòng đầu
df.info()             # Kiểu dữ liệu, null counts
df.describe()         # Thống kê cơ bản
df.shape              # (rows, columns)
df.isnull().sum()     # Đếm null mỗi cột

# Filter & Transform
df[df["age"] > 25]                          # Filter
df["age_group"] = df["age"].apply(          # New column
    lambda x: "young" if x < 30 else "senior"
)
df.groupby("category").agg({"price": ["mean", "sum", "count"]})

# Xử lý missing data
df.dropna(subset=["name"])                  # Bỏ rows null
df["age"].fillna(df["age"].median(), inplace=True)  # Fill median

# Merge & Join
merged = pd.merge(df1, df2, on="user_id", how="left")
```

### Scikit-learn — ML cơ bản
```python
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, 
    f1_score, classification_report, confusion_matrix
)
from sklearn.pipeline import Pipeline
import numpy as np

# === PIPELINE CHUẨN ===

# 1. Load & prepare data
X = df[["feature1", "feature2", "feature3"]].values
y = df["target"].values

# 2. Train/Test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# 3. Build pipeline (preprocessing + model)
pipeline = Pipeline([
    ("scaler", StandardScaler()),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42,
    ))
])

# 4. Train
pipeline.fit(X_train, y_train)

# 5. Evaluate
y_pred = pipeline.predict(X_test)
print(classification_report(y_test, y_pred))
print(f"Accuracy:  {accuracy_score(y_test, y_pred):.4f}")
print(f"Precision: {precision_score(y_test, y_pred, average='weighted'):.4f}")
print(f"Recall:    {recall_score(y_test, y_pred, average='weighted'):.4f}")
print(f"F1 Score:  {f1_score(y_test, y_pred, average='weighted'):.4f}")

# 6. Cross-validation
cv_scores = cross_val_score(pipeline, X, y, cv=5, scoring="f1_weighted")
print(f"CV F1: {cv_scores.mean():.4f} ± {cv_scores.std():.4f}")
```

### Evaluation Metrics — Hiểu sâu
```
                    Predicted
                 Positive  Negative
Actual Positive  |  TP   |   FN   |
Actual Negative  |  FP   |   TN   |

Accuracy  = (TP + TN) / (TP + TN + FP + FN)  — Tỷ lệ dự đoán đúng
Precision = TP / (TP + FP)                     — Trong số dự đoán Positive, bao nhiêu đúng?
Recall    = TP / (TP + FN)                     — Trong số thực tế Positive, bao nhiêu tìm được?
F1 Score  = 2 * (P * R) / (P + R)             — Harmonic mean of P & R

🎯 Khi nào dùng metric nào?
- Accuracy:  Khi data balanced
- Precision: Khi false positive tốn kém (spam detection)
- Recall:    Khi false negative nguy hiểm (bệnh, fraud)
- F1:        Khi cần balance giữa P & R
- AUC-ROC:   Khi cần đánh giá tổng thể ở mọi threshold
```

### 📝 Bài tập tuần 1
1. **Titanic Survival Prediction** – Kaggle competition, data preprocessing + Random Forest
2. **Sentiment Analysis** (Scikit-learn) – TF-IDF + Logistic Regression trên movie reviews
3. **EDA Report** – Phân tích exploratory cho 1 dataset, visualize với matplotlib/seaborn

---

## 📘 Tuần 2–3: Deep Learning & Transformer

### PyTorch Fundamentals
```python
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader

# === TENSORS ===
x = torch.tensor([1, 2, 3], dtype=torch.float32)
matrix = torch.randn(3, 4)          # Random normal
zeros = torch.zeros(2, 3)
ones = torch.ones(5, 5)

# GPU
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
x = x.to(device)

# Operations
y = torch.matmul(matrix, matrix.T)   # Matrix multiply
z = torch.relu(x)                     # ReLU activation

# === CUSTOM DATASET ===
class TextDataset(Dataset):
    def __init__(self, texts: list[str], labels: list[int]):
        self.texts = texts
        self.labels = labels
    
    def __len__(self) -> int:
        return len(self.texts)
    
    def __getitem__(self, idx: int):
        return self.texts[idx], self.labels[idx]

# DataLoader
dataset = TextDataset(texts=["hello", "world"], labels=[0, 1])
dataloader = DataLoader(dataset, batch_size=32, shuffle=True, num_workers=2)

# === NEURAL NETWORK ===
class SimpleClassifier(nn.Module):
    def __init__(self, input_dim: int, hidden_dim: int, num_classes: int):
        super().__init__()
        self.network = nn.Sequential(
            nn.Linear(input_dim, hidden_dim),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(hidden_dim, hidden_dim // 2),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(hidden_dim // 2, num_classes),
        )
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.network(x)

# === TRAINING LOOP ===
model = SimpleClassifier(input_dim=768, hidden_dim=256, num_classes=3).to(device)
optimizer = optim.Adam(model.parameters(), lr=1e-3, weight_decay=1e-5)
criterion = nn.CrossEntropyLoss()
scheduler = optim.lr_scheduler.StepLR(optimizer, step_size=5, gamma=0.5)

# Training
num_epochs = 10
for epoch in range(num_epochs):
    model.train()
    total_loss = 0
    correct = 0
    total = 0
    
    for batch_x, batch_y in dataloader:
        batch_x, batch_y = batch_x.to(device), batch_y.to(device)
        
        # Forward pass
        outputs = model(batch_x)
        loss = criterion(outputs, batch_y)
        
        # Backward pass
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        total_loss += loss.item()
        _, predicted = outputs.max(1)
        total += batch_y.size(0)
        correct += predicted.eq(batch_y).sum().item()
    
    scheduler.step()
    acc = 100. * correct / total
    print(f"Epoch {epoch+1}/{num_epochs} | Loss: {total_loss:.4f} | Acc: {acc:.2f}%")

# Evaluation
model.eval()
with torch.no_grad():
    outputs = model(test_x)
    _, predicted = outputs.max(1)
```

### ⭐ Transformer Architecture — Chi tiết
```
Input: "The cat sat on the mat"

                ┌──────────────────────────────┐
                │     INPUT EMBEDDING           │
                │  Word Embedding + Positional  │
                └──────────┬───────────────────┘
                           │
                ┌──────────▼───────────────────┐
                │   MULTI-HEAD SELF-ATTENTION   │
                │                               │
                │   Q = X · W_Q  (Query)       │
                │   K = X · W_K  (Key)         │
                │   V = X · W_V  (Value)       │
                │                               │
                │   Attention(Q,K,V) =          │
                │     softmax(QK^T/√d_k) · V   │
                │                               │
                │   8 heads → concat → Linear  │
                └──────────┬───────────────────┘
                           │ + Residual Connection
                ┌──────────▼───────────────────┐
                │       LAYER NORM              │
                └──────────┬───────────────────┘
                           │
                ┌──────────▼───────────────────┐
                │     FEED-FORWARD NETWORK      │
                │   FFN(x) = ReLU(xW₁+b₁)W₂+b₂│
                └──────────┬───────────────────┘
                           │ + Residual Connection
                ┌──────────▼───────────────────┐
                │       LAYER NORM              │
                └──────────┬───────────────────┘
                           │
                     × N layers (6, 12, 24...)
                           │
                ┌──────────▼───────────────────┐
                │       OUTPUT HEAD             │
                └──────────────────────────────┘

⭐ Concepts quan trọng:
1. Self-Attention: Mỗi token "nhìn" tất cả tokens khác
2. Multi-Head: Nhiều "góc nhìn" khác nhau (8 heads)
3. Positional Encoding: Thêm thông tin vị trí (vì không có recurrence)
4. Residual Connection: x + sublayer(x) — giúp train sâu
5. Layer Normalization: Stabilize training
```

```python
# Simplified Self-Attention implementation
import torch
import torch.nn as nn
import math

class SelfAttention(nn.Module):
    def __init__(self, embed_dim: int, num_heads: int):
        super().__init__()
        self.num_heads = num_heads
        self.head_dim = embed_dim // num_heads
        
        self.query = nn.Linear(embed_dim, embed_dim)
        self.key = nn.Linear(embed_dim, embed_dim)
        self.value = nn.Linear(embed_dim, embed_dim)
        self.out = nn.Linear(embed_dim, embed_dim)
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        batch_size, seq_len, embed_dim = x.shape
        
        # Project Q, K, V
        Q = self.query(x).view(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)
        K = self.key(x).view(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)
        V = self.value(x).view(batch_size, seq_len, self.num_heads, self.head_dim).transpose(1, 2)
        
        # Attention scores
        scores = torch.matmul(Q, K.transpose(-2, -1)) / math.sqrt(self.head_dim)
        attention_weights = torch.softmax(scores, dim=-1)
        
        # Weighted sum
        context = torch.matmul(attention_weights, V)
        context = context.transpose(1, 2).contiguous().view(batch_size, seq_len, embed_dim)
        
        return self.out(context)
```

### NLP với Hugging Face
```python
from transformers import (
    AutoTokenizer, AutoModel, AutoModelForSequenceClassification,
    Trainer, TrainingArguments, pipeline
)
from datasets import load_dataset
import torch

# === 1. PIPELINE (cách đơn giản nhất) ===
classifier = pipeline("sentiment-analysis")
result = classifier("I love this product!")
# [{'label': 'POSITIVE', 'score': 0.9998}]

summarizer = pipeline("summarization")
ner = pipeline("ner", grouped_entities=True)
qa = pipeline("question-answering")

# === 2. TOKENIZATION ===
tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")

text = "Hello, how are you?"
tokens = tokenizer(
    text,
    padding="max_length",
    truncation=True,
    max_length=128,
    return_tensors="pt",
)
print(tokens["input_ids"])       # Token IDs
print(tokens["attention_mask"])  # 1 = real token, 0 = padding

# Decode back
decoded = tokenizer.decode(tokens["input_ids"][0], skip_special_tokens=True)

# === 3. FINE-TUNING ===
# Load dataset
dataset = load_dataset("imdb")  # Movie reviews
dataset = dataset.map(
    lambda x: tokenizer(x["text"], padding="max_length", truncation=True, max_length=256),
    batched=True,
)
dataset.set_format("torch", columns=["input_ids", "attention_mask", "label"])

# Load model
model = AutoModelForSequenceClassification.from_pretrained(
    "bert-base-uncased",
    num_labels=2,
)

# Training
training_args = TrainingArguments(
    output_dir="./results",
    num_train_epochs=3,
    per_device_train_batch_size=16,
    per_device_eval_batch_size=64,
    learning_rate=2e-5,
    weight_decay=0.01,
    evaluation_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
    logging_steps=100,
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=dataset["train"].select(range(5000)),  # Subset for demo
    eval_dataset=dataset["test"].select(range(1000)),
)

trainer.train()

# === 4. EMBEDDINGS ===
model = AutoModel.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")
tokenizer = AutoTokenizer.from_pretrained("sentence-transformers/all-MiniLM-L6-v2")

def get_embedding(text: str) -> list[float]:
    inputs = tokenizer(text, return_tensors="pt", padding=True, truncation=True)
    with torch.no_grad():
        outputs = model(**inputs)
    # Mean pooling
    embeddings = outputs.last_hidden_state.mean(dim=1)
    return embeddings[0].tolist()

embedding = get_embedding("AI Engineer is a great job")
print(f"Embedding dim: {len(embedding)}")  # 384
```

### 📝 Bài tập Phase 2
1. **Text Classification** – Fine-tune BERT trên Vietnamese news dataset
2. **Named Entity Recognition** – Hugging Face NER pipeline
3. **Semantic Similarity** – Tính cosine similarity giữa các câu
4. **Simple QA System** – Extractive QA với Hugging Face pipeline

---

## 🏁 Checklist hoàn thành Phase 2

- [ ] Pandas, NumPy data processing thành thạo
- [ ] Scikit-learn: train, evaluate, cross-validate
- [ ] Hiểu rõ Precision, Recall, F1, AUC-ROC
- [ ] PyTorch: tensors, Dataset, DataLoader, training loop
- [ ] **Giải thích Transformer architecture bằng lời** ⭐
- [ ] Tokenization: BPE, WordPiece hiểu cơ bản
- [ ] Hugging Face: pipeline, tokenizer, fine-tuning
- [ ] Embeddings: tạo & so sánh text embeddings

---

## ➡️ Tiếp theo: [Phase 3 — LLM & Prompt Engineering](../phase-3-llm-prompt-engineering/README.md)
