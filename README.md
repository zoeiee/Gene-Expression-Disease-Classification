Gene Expression Classification – GSE19804
Overview

This project performs binary classification of gene expression data from the GEO dataset GSE19804 using machine learning models.

Biological Background

GSE19804 contains gene expression profiles from lung cancer patients, comparing tumor tissue with adjacent normal lung tissue.
Lung cancer remains one of the leading causes of cancer mortality worldwide. Accurate molecular classification using gene expression data enables:
Early detection
Biomarker discovery
Personalized therapeutic strategies
This project treats the task as a binary classification problem (Tumor vs Normal) using high-dimensional transcriptomic data.

Dataset Characteristics
Samples: ~120 (Tumor + Normal)
Features: ~20,000+ genes (before filtering)
Problem type: High-dimensional, low-sample-size (p >> n)
This setting is particularly prone to:
Overfitting
Multicollinearity
Curse of dimensionality
Variance-based filtering was applied to remove near-constant genes and reduce noise before model training.


The workflow includes:
Data loading and preprocessing
Feature filtering (variance-based selection)
Scaling and train–test split
Model training (Logistic Regression & Random Forest)
Cross-validation (ROC-AUC)
PCA visualization
Confusion matrix evaluation
The goal is to classify samples based on gene expression profiles.

Dataset
Source: NCBI GEO
Accession: GSE19804
Format: Series matrix file
Structure:
Rows → Genes
Columns → Samples
Labels extracted from!Sample_characteristics_ch1

After preprocessing:
Data is transposed to (samples × genes) format
Labels are encoded using LabelEncoder

Workflow
1️⃣ Data Preprocessing
Remove low-variance genes using:
VarianceThreshold(threshold=0.01)
Standardize features:
StandardScaler()
Stratified train-test split (80–20)

2️⃣ Models Used
Logistic Regression
max_iter=5000
Linear classifier
Suitable for high-dimensional biological data
Random Forest
n_estimators=200
Captures nonlinear relationships
Robust to noise

3️⃣ Evaluation Metrics
Classification Report (Precision, Recall, F1-score)
ROC-AUC (5-fold cross-validation)
Confusion Matrix
PCA (2D projection visualization)

Visualizations
PCA projection to visualize class separability
Confusion matrix for model performance analysis
