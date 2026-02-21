Gene Expression Classification – GSE19804
Overview

This project performs binary classification of gene expression data from the GEO dataset GSE19804 using machine learning models.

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
