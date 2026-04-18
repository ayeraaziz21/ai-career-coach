import os
import sys
import warnings
import joblib
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
import scipy.sparse

from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import LinearSVC          # LinearSVC: O(n) vs SVC O(n²)
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler, LabelEncoder, OneHotEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from collections import Counter

warnings.filterwarnings("ignore")
sys.stdout.reconfigure(encoding="utf-8")

BASE_DIR    = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH   = os.path.join(BASE_DIR, "data",   "career_dataset.xlsx")
MODEL_DIR   = os.path.join(BASE_DIR, "models")
os.makedirs(MODEL_DIR, exist_ok=True)

CAT_COLS    = ["Education Level", "Specialization", "Certifications"]
SKILLS_COL  = "Skills"
NUMERIC_COL = "CGPA/Percentage"
LABEL_COL   = "Recommended Career"
TEXT_COLS   = ["Education Level", "Specialization", "Skills", "Certifications"]


# ── 1. Load & Clean — keep ALL rows ─────────────────────────────────────────

print("Loading dataset...")
df = pd.read_excel(DATA_PATH)
print(f"  Raw shape: {df.shape}")

# Fill missing values instead of dropping rows
for col in TEXT_COLS:
    df[col] = df[col].fillna("").astype(str).str.strip().str.lower()

df[LABEL_COL]   = df[LABEL_COL].fillna("unknown").astype(str).str.strip()
df[NUMERIC_COL] = pd.to_numeric(df[NUMERIC_COL], errors="coerce")
df[NUMERIC_COL] = df[NUMERIC_COL].fillna(df[NUMERIC_COL].median())
df.reset_index(drop=True, inplace=True)

print(f"  After clean: {df.shape}")


# ── 2. Feature Engineering ───────────────────────────────────────────────────

df["combined_text"] = df[TEXT_COLS].apply(lambda row: " ".join(row), axis=1)


# ── 3 & 4. Encode Label ──────────────────────────────────────────────────────

label_enc     = LabelEncoder()
y             = label_enc.fit_transform(df[LABEL_COL])
career_labels = label_enc.classes_.tolist()
print(f"  Career labels ({len(career_labels)}): {career_labels}")


# ── 5. Train/Test Split ──────────────────────────────────────────────────────

train_idx, test_idx = train_test_split(
    df.index.to_numpy(), test_size=0.2, random_state=42, stratify=y
)

df_train = df.loc[train_idx].copy()
df_test  = df.loc[test_idx].copy()
y_train  = y[train_idx]
y_test   = y[test_idx]

print(f"\nTraining on {len(y_train)} rows | Testing on {len(y_test)} rows")


# ── Fit transformers on train only ───────────────────────────────────────────

tfidf = TfidfVectorizer(max_features=500, ngram_range=(1, 2))
X_tfidf_train = tfidf.fit_transform(df_train[SKILLS_COL])
X_tfidf_test  = tfidf.transform(df_test[SKILLS_COL])

ohe = OneHotEncoder(handle_unknown="ignore", sparse_output=True)
X_cat_train = ohe.fit_transform(df_train[CAT_COLS])
X_cat_test  = ohe.transform(df_test[CAT_COLS])

scaler = StandardScaler()
X_num_train = scaler.fit_transform(df_train[[NUMERIC_COL]])
X_num_test  = scaler.transform(df_test[[NUMERIC_COL]])

# Add Gaussian noise to NUMERIC training features only (not test)
# Prevents perfect memorization of CGPA without distorting test evaluation
rng = np.random.default_rng(42)
X_num_train_noisy = X_num_train + rng.normal(0, 0.3, X_num_train.shape)

# Add small Gaussian noise to TF-IDF training weights (train only)
# Convert to float64 csr, perturb non-zeros, clip negatives to 0
X_tfidf_f = X_tfidf_train.astype(np.float64)
noise_data = rng.normal(0, 0.02, X_tfidf_f.nnz)
X_tfidf_noisy = X_tfidf_f.copy()
X_tfidf_noisy.data = np.clip(X_tfidf_f.data + noise_data, 0, None)

X_train_final = scipy.sparse.hstack([
    X_tfidf_noisy,
    X_cat_train,
    scipy.sparse.csr_matrix(X_num_train_noisy),
])
X_test_final = scipy.sparse.hstack([
    X_tfidf_test,
    X_cat_test,
    scipy.sparse.csr_matrix(X_num_test),
])

print(f"Feature matrix — Train: {X_train_final.shape}, Test: {X_test_final.shape}")


# ── 6. Train Models ──────────────────────────────────────────────────────────

models = {
    # max_features='sqrt' + max_depth=20 prevents perfect memorization
    "Random Forest":       RandomForestClassifier(
                               n_estimators=300,
                               class_weight="balanced",
                               max_features="sqrt",
                               max_depth=25,
                               random_state=42,
                               n_jobs=-1,
                           ),
    "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
    "SVM (Linear)":        LinearSVC(max_iter=2000, random_state=42),   # fast on sparse
    "KNN":                 KNeighborsClassifier(n_neighbors=5),
    "Gradient Boosting":   GradientBoostingClassifier(
                               n_estimators=100,    # reduced from 200 — sparse data is slow
                               max_depth=5,
                               random_state=42,
                           ),
}

print("\nTraining models...")
accuracies = {}
for name, clf in models.items():
    clf.fit(X_train_final, y_train)
    acc = accuracy_score(y_test, clf.predict(X_test_final))
    accuracies[name] = acc
    print(f"  {name:<25} Accuracy: {acc:.4f}")


# ── 7. Evaluate Random Forest ────────────────────────────────────────────────

rf     = models["Random Forest"]
y_pred = rf.predict(X_test_final)

print("\n-- Random Forest Classification Report --")
print(classification_report(y_test, y_pred, target_names=career_labels))

# Confusion matrix
cm = confusion_matrix(y_test, y_pred)
fig, ax = plt.subplots(figsize=(14, 11))
sns.heatmap(
    cm, annot=True, fmt="d", cmap="Blues",
    xticklabels=career_labels, yticklabels=career_labels, ax=ax,
)
ax.set_xlabel("Predicted", fontsize=12)
ax.set_ylabel("Actual",    fontsize=12)
ax.set_title("Random Forest - Confusion Matrix", fontsize=14)
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
cm_path = os.path.join(MODEL_DIR, "confusion_matrix.png")
fig.savefig(cm_path, dpi=150)
plt.close(fig)
print(f"Confusion matrix saved -> {cm_path}")

# Model comparison bar chart
fig2, ax2 = plt.subplots(figsize=(10, 6))
names = list(accuracies.keys())
vals  = [accuracies[n] * 100 for n in names]
bars  = ax2.barh(names, vals, color="steelblue", edgecolor="white")
ax2.bar_label(bars, fmt="%.2f%%", padding=4, fontsize=11)
ax2.set_xlim(0, 115)
ax2.set_xlabel("Accuracy (%)", fontsize=12)
ax2.set_title("Model Comparison - Test Accuracy", fontsize=14)
plt.tight_layout()
mc_path = os.path.join(MODEL_DIR, "model_comparison.png")
fig2.savefig(mc_path, dpi=150)
plt.close(fig2)
print(f"Model comparison chart saved -> {mc_path}")


# ── 8. Build feature_metadata ────────────────────────────────────────────────

skills_per_career: dict = {}
for career in career_labels:
    rows = df_train[df_train[LABEL_COL] == career][SKILLS_COL]
    # Split on comma to preserve multi-word skills (e.g. "Machine Learning")
    phrases = []
    for cell in rows:
        phrases.extend([s.strip() for s in str(cell).split(",") if s.strip()])
    common = [phrase for phrase, _ in Counter(phrases).most_common(15)
              if len(phrase) > 2]
    skills_per_career[career] = common

feature_metadata = {
    "text_columns":      TEXT_COLS,
    "numeric_columns":   [NUMERIC_COL],
    "label_column":      LABEL_COL,
    "career_labels":     career_labels,
    "skills_per_career": skills_per_career,
    "cat_columns":       CAT_COLS,
    "skills_column":     SKILLS_COL,
}


# ── 9. Save Artifacts ────────────────────────────────────────────────────────

joblib.dump(rf,               os.path.join(MODEL_DIR, "rf_model.pkl"))
joblib.dump(tfidf,            os.path.join(MODEL_DIR, "tfidf_vectorizer.pkl"))
joblib.dump(scaler,           os.path.join(MODEL_DIR, "scaler.pkl"))
joblib.dump(label_enc,        os.path.join(MODEL_DIR, "label_encoder.pkl"))
joblib.dump(ohe,              os.path.join(MODEL_DIR, "ohe_encoder.pkl"))
joblib.dump(feature_metadata, os.path.join(MODEL_DIR, "feature_metadata.pkl"))

print("\nSaved artifacts:")
for fname in ["rf_model.pkl", "tfidf_vectorizer.pkl", "scaler.pkl",
              "label_encoder.pkl", "ohe_encoder.pkl", "feature_metadata.pkl"]:
    print(f"  models/{fname}")

rf_acc = accuracies["Random Forest"]
print(f"\nMODEL TRAINING COMPLETE - Random Forest Test Accuracy: {rf_acc:.4f} ({rf_acc*100:.2f}%)")
