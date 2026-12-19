# RescueBite – Machine Learning Component

## Overview

The machine learning component of RescueBite aims to support food businesses in estimating future product sales using historical sales data. Random Forest Regression is implemented as the initial forecasting approach to support informed production planning and potential food waste prevention.

## Dataset

- Name: French Bakery Daily Sales
- Author: Matthieu Gimbert
- Source: Kaggle
- Original transaction records: 234,005
- Original product labels: 149
- Historical period: January 2021 – September 2022

Dataset source:

https://www.kaggle.com/datasets/matthieugimbert/french-bakery-daily-sales

The original dataset and generated data files are excluded from version control pending licence verification.

## Machine Learning Pipeline

1. Dataset collection
2. Data cleaning and preprocessing
3. Exploratory data analysis
4. Feature engineering
5. Chronological training and testing split
6. Random Forest Regression training
7. Baseline comparison and model evaluation

## Technologies

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib

## Project Structure

- data/raw/ – Original dataset
- data/processed/ – Cleaned and feature-engineered datasets
- scripts/ – Machine learning implementation
- models/ – Trained model files
- results/ – Evaluation results and visualisations
- requirements.txt – Python dependencies

## Reproducing the Experiment

From the RescueBite repository root, create and activate the Python environment:

```bash
python3 -m venv ml/.venv
source ml/.venv/bin/activate
python -m pip install -r ml/requirements.txt
```

Obtain the original Bakery sales.csv dataset from its source and place it inside ml/data/raw/.

Run the scripts in the following order:

```bash
python ml/scripts/preprocess.py
python ml/scripts/exploratory_analysis.py
python ml/scripts/feature_engineering.py
python ml/scripts/train_model.py
```

## Preliminary Evaluation Results

| Model | MAE | RMSE | R² |
|---|---|---|---|
| Previous-day baseline | 6.7913 | 17.6209 | 0.8959 |
| Historical average baseline | 6.2190 | 17.2058 | 0.9007 |
| Random Forest Regression | 4.6713 | 11.7232 | 0.9539 |

The Random Forest model achieved the lowest prediction errors among the evaluated forecasting approaches.

## Current Limitations

- Historical sales are used as a proxy for customer demand.
- Actual production and food waste quantities are unavailable.
- Evaluation is restricted to eligible recorded positive sales days.
- The forecasting dataset retains 95 of the original 149 product labels.
- Seven product labels in the test dataset were unseen during training.
- The model underestimates some extreme sales peaks.
- Generalisability to Nepalese food businesses has not been established.
- Hyperparameter optimisation and external validation remain future work.

## Future Development

- Improve feature engineering and missing observation handling.
- Conduct time-series cross-validation and hyperparameter optimisation.
- Evaluate additional forecasting baselines.
- Improve product-level forecasting performance.
- Integrate the forecasting model with the ASP.NET Core backend.
- Display sales predictions within the RescueBite food business dashboard.

## Development Status

Initial standalone machine learning prototype successfully implemented and evaluated. Application integration remains pending.