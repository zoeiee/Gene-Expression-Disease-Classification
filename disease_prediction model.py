import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing import StandardScaler, LabelEncoder
from sklearn.feature_selection import VarianceThreshold, SelectFromModel
from sklearn.decomposition import PCA

from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
#from xgboost import XGBClassifier

from sklearn.metrics import classification_report, confusion_matrix, roc_auc_score, roc_curve

import shap

df = pd.read_csv(
    "GSE19804_series_matrix.txt",
    sep="\t",
    comment="!",
    index_col=0
)

print("Original shape (genes x samples):", df.shape)
df.head()
X = df.T
print("Transposed shape (samples x genes):", X.shape)

labels = []

with open("GSE19804_series_matrix.txt") as f:
    for line in f:
        if "!Sample_characteristics_ch1" in line:
            parts = line.strip().split("\t")
            labels = [p.split(": ")[1] for p in parts[1:]]
            break

print(labels[:10])
print("Number of labels:", len(labels))
le = LabelEncoder()
y = le.fit_transform(labels)

print("Classes:", le.classes_)
print("y shape:", y.shape)
print("X shape:", X.shape)
print("y length:", len(y))
selector = VarianceThreshold(threshold=0.01)
X_filtered = selector.fit_transform(X)

print("After variance filtering:", X_filtered.shape)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_filtered)

X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.2, random_state=42, stratify=y
)

print("Train size:", X_train.shape)
print("Test size:", X_test.shape)

lr = LogisticRegression(max_iter=5000)
lr.fit(X_train, y_train)

y_pred_lr = lr.predict(X_test)

print("Logistic Regression Results")
print(classification_report(y_test, y_pred_lr))
rf = RandomForestClassifier(n_estimators=200, random_state=42)
rf.fit(X_train, y_train)

y_pred_rf = rf.predict(X_test)

print("Random Forest Results")
print(classification_report(y_test, y_pred_rf))



models = {
    "Logistic Regression": LogisticRegression(max_iter=5000),
    "Random Forest": RandomForestClassifier(n_estimators=200)
}

for name, model in models.items():
    scores = cross_val_score(model, X_scaled, y, cv=5, scoring='roc_auc')
    print(name, "Mean ROC-AUC:", scores.mean())

from sklearn.decomposition import PCA

pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

plt.scatter(X_pca[:,0], X_pca[:,1], c=y)
plt.title("PCA Projection of Samples")
plt.xlabel("PC1")
plt.ylabel("PC2")
plt.show()

from sklearn.metrics import ConfusionMatrixDisplay

ConfusionMatrixDisplay.from_estimator(rf, X_scaled, y)
plt.title("Confusion Matrix - Random Forest")
plt.show()