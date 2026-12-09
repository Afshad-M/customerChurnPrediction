# Telco Customer Churn Prediction

Predict customer churn on the Telco Customer Churn dataset from Kaggle.

## Repo structure

```
README.md
requirements.txt
.gitignore
data/raw/            original dataset as downloaded (CSV files are not tracked)
notebooks/
  01_eda.ipynb
  02_modelling.ipynb
results/figures/     saved plots
report/              report files
```

## How to run

1. Create a virtual environment: `python -m venv venv`, then activate it.
2. Install the dependencies: `pip install -r requirements.txt`
3. Download the Telco Customer Churn CSV from Kaggle into `data/raw/`.
4. Run the notebooks in `notebooks/` in order: 01, then 02.

## Code appendix

The appendix is generated with `jupyter nbconvert --to script notebooks/*.ipynb`.

## Results

