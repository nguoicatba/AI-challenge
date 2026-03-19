# 📝 Phase 2 — Bài tập chi tiết

> ML cơ bản, Deep Learning, Transformer, Hugging Face

---

## Bài 1: Data Explorer
**Mục tiêu:** Pandas, NumPy, data analysis

```python
# === YÊU CẦU ===
# 1. Download dataset Titanic từ: 
#    https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv
#
# 2. Phân tích dữ liệu:
#    a) Có bao nhiêu hành khách? Bao nhiêu sống sót?
#    b) Tỷ lệ sống sót theo giới tính (male/female)?
#    c) Tỷ lệ sống sót theo hạng vé (1st, 2nd, 3rd)?
#    d) Tuổi trung bình của người sống sót vs không sống sót?
#    e) Top 5 mức giá vé phổ biến nhất?
#
# 3. Xử lý missing data:
#    - Cột Age: fill bằng median
#    - Cột Embarked: fill bằng mode
#    - Cột Cabin: drop
#
# 4. In kết quả dạng bảng đẹp

# pip install pandas numpy

# === OUTPUT MẪU ===
# === TITANIC DATA ANALYSIS ===
# Total passengers: 891
# Survived: 342 (38.4%)
#
# Survival by Gender:
#   Female: 74.2%
#   Male:   18.9%
#
# Survival by Class:
#   1st Class: 62.9%
#   2nd Class: 47.3%
#   3rd Class: 24.2%
```

---

## Bài 2: Titanic Prediction
**Mục tiêu:** Scikit-learn ML pipeline

```python
# === YÊU CẦU ===
# Dùng dataset Titanic từ bài 1, build ML model predict survival
#
# Steps:
# 1. Feature engineering:
#    - Encode Sex (male=0, female=1)
#    - One-hot encode Embarked
#    - Chọn features: Pclass, Sex, Age, SibSp, Parch, Fare, Embarked
#
# 2. Train 3 models:
#    - Logistic Regression
#    - Random Forest
#    - Gradient Boosting (sklearn.ensemble.GradientBoostingClassifier)
#
# 3. Evaluate mỗi model:
#    - Accuracy, Precision, Recall, F1
#    - Confusion Matrix
#    - Cross-validation (5-fold)
#
# 4. So sánh 3 models trong 1 bảng
# 5. Chọn best model, giải thích tại sao

# pip install scikit-learn

# === OUTPUT MẪU ===
# === MODEL COMPARISON ===
# ┌──────────────────────┬──────────┬───────────┬────────┬────────┐
# │ Model                │ Accuracy │ Precision │ Recall │ F1     │
# ├──────────────────────┼──────────┼───────────┼────────┼────────┤
# │ Logistic Regression  │ 0.7989   │ 0.7647    │ 0.7222 │ 0.7429 │
# │ Random Forest        │ 0.8212   │ 0.8000    │ 0.7333 │ 0.7652 │
# │ Gradient Boosting    │ 0.8380   │ 0.8182    │ 0.7500 │ 0.7826 │
# └──────────────────────┴──────────┴───────────┴────────┴────────┘
```

---

## Bài 3: Sentiment Analyzer
**Mục tiêu:** NLP cơ bản, text classification

```python
# === YÊU CẦU ===
# Build sentiment analysis KHÔNG dùng deep learning (chỉ sklearn)
#
# 1. Dataset: IMDB reviews (hoặc tạo 50+ reviews tự viết)
#    - Positive: "Great movie, loved it!"
#    - Negative: "Terrible film, waste of time"
#
# 2. Text preprocessing:
#    - Lowercase
#    - Remove punctuation & numbers
#    - Remove stop words
#    - TF-IDF vectorization
#
# 3. Train: Logistic Regression + TF-IDF
# 4. Evaluate: Accuracy, classification report
# 5. Test với 5 câu tự viết
#
# Bonus: So sánh TF-IDF vs CountVectorizer

# === OUTPUT MẪU ===
# Input: "This movie was absolutely fantastic!"
# Prediction: POSITIVE (confidence: 0.92)
#
# Input: "I wasted 2 hours on this garbage"
# Prediction: NEGATIVE (confidence: 0.87)
```

---

## Bài 4: PyTorch Neural Network
**Mục tiêu:** PyTorch basics, training loop

```python
# === YÊU CẦU ===
# Build neural network phân loại Iris dataset (sklearn.datasets.load_iris)
#
# 1. Load data, split train/test (80/20)
# 2. Build network:
#    - Input: 4 features
#    - Hidden 1: 64 neurons + ReLU + Dropout(0.3)
#    - Hidden 2: 32 neurons + ReLU
#    - Output: 3 classes (softmax)
#
# 3. Training:
#    - Loss: CrossEntropyLoss
#    - Optimizer: Adam (lr=0.001)
#    - Epochs: 100
#    - Print loss mỗi 10 epochs
#
# 4. Evaluate: Accuracy on test set
# 5. Plot training loss curve (matplotlib)

# pip install torch matplotlib

# === OUTPUT MẪU ===
# Epoch 10/100  | Loss: 0.8234  | Train Acc: 72.5%
# Epoch 20/100  | Loss: 0.4567  | Train Acc: 88.3%
# ...
# Epoch 100/100 | Loss: 0.0523  | Train Acc: 98.3%
#
# Test Accuracy: 96.7%
```

---

## Bài 5: Hugging Face Text Classifier
**Mục tiêu:** Hugging Face pipeline, fine-tuning

```python
# === YÊU CẦU ===
# 1. Sử dụng pipeline sentiment-analysis:
#    - Test 10 câu tiếng Anh
#    - In label + confidence score
#
# 2. Sử dụng pipeline summarization:
#    - Tóm tắt 1 đoạn văn dài (news article)
#
# 3. Text Embedding:
#    - Dùng sentence-transformers "all-MiniLM-L6-v2"
#    - Tạo embeddings cho 5 câu
#    - Tính cosine similarity giữa từng cặp
#    - In ma trận similarity
#
# 4. (Bonus) Fine-tune BERT trên small dataset:
#    - Dùng datasets library load "imdb" (subset 1000 samples)
#    - Fine-tune 1 epoch
#    - Evaluate accuracy

# pip install transformers torch sentence-transformers datasets

# === OUTPUT MẪU ===
# === SENTIMENT ANALYSIS ===
# "I love Python!" → POSITIVE (0.9998)
# "This is terrible" → NEGATIVE (0.9995)
#
# === SIMILARITY MATRIX ===
#                  Sent1  Sent2  Sent3  Sent4
# AI Engineer      1.00   0.82   0.35   0.12
# ML Developer     0.82   1.00   0.40   0.15
# Pizza Recipe     0.35   0.40   1.00   0.20
# Weather Today    0.12   0.15   0.20   1.00
```

---

## 🏁 Tổng kết Phase 2

| # | Bài tập | Độ khó | Kỹ năng |
|---|---------|--------|---------|
| 1 | Data Explorer | ⭐⭐ | Pandas, analysis |
| 2 | Titanic Prediction | ⭐⭐ | Scikit-learn, ML |
| 3 | Sentiment Analyzer | ⭐⭐ | NLP, TF-IDF |
| 4 | PyTorch Neural Net | ⭐⭐⭐ | PyTorch, training |
| 5 | Hugging Face Classifier | ⭐⭐ | Transformers, embeddings |

> ✅ **Hoàn thành ≥ 4/5 bài** → Sẵn sàng chuyển sang Phase 3!
