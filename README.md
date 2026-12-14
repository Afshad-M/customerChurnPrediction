# Telco Customer Churn Prediction

CM2604 Machine Learning, Coursework Part 01 (individual).
Predict whether a telecom customer will churn using **KNN**, **Logistic Regression** and **Random Forest** (scikit-learn).

Dataset: Telco Customer Churn (Kaggle: blastchar/telco-customer-churn), 7,043 customers, 26.5% churn.

## What is in this repo
```
churn_prediction.ipynb   the whole project in one notebook (EDA, preprocessing, models, tuning, evaluation)
data/                    the dataset CSV
figures/                 charts saved by the notebook
results/                 result tables saved by the notebook (CSV)
requirements.txt
```

## How to run
```bash
python -m venv .venv
.venv\Scripts\activate        # Windows (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
jupyter notebook churn_prediction.ipynb
```
Run all cells from the top. A fixed seed (`random_state=42`) is used, so results repeat.

## Method in short
1. EDA and cleaning (blank `TotalCharges` set to 0, `customerID` dropped)
2. Stratified 80/20 train/test split
3. Pipeline: StandardScaler on numeric columns + one-hot encoding, fitted on training data only
4. Setting 1: default hyper-parameters. Setting 2: GridSearchCV (5-fold stratified CV, scored on F1)
5. Evaluation on the test set: accuracy, precision, recall, F1, ROC-AUC, confusion matrices, ROC curves
6. Feature importance and a fairness check (gender, senior citizen)

## Test results
| Model | Setting | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| KNN | Default | 0.554 | 0.532 | 0.543 | 0.777 |
| KNN | Tuned | 0.582 | 0.570 | 0.576 | 0.826 |
| Logistic Regression | Default | 0.657 | 0.559 | 0.604 | 0.842 |
| Logistic Regression | Tuned | 0.510 | 0.786 | 0.618 | 0.841 |
| Random Forest | Default | 0.612 | 0.481 | 0.539 | 0.821 |
| Random Forest | Tuned | 0.529 | 0.778 | 0.630 | 0.840 |
