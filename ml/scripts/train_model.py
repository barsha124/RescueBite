
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Define paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_FILE = (
    BASE_DIR / "data/processed/forecasting_dataset.csv"
)

MODEL_DIR = BASE_DIR / "models"
RESULTS_DIR = BASE_DIR / "results"

MODEL_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

print("RESCUEBITE - RANDOM FOREST REGRESSION")
print("=" * 55)

# 1. Load forecasting dataset
df = pd.read_csv(DATA_FILE, parse_dates=["date"])

df = df.sort_values(["date", "article"])

# 2. Define features and target
categorical_features = ["article"]

numerical_features = [
    "day_of_week",
    "day_of_month",
    "month",
    "is_weekend",
    "lag_1",
    "lag_7",
    "lag_14",
    "rolling_mean_7",
    "history_days_7"
]

features = categorical_features + numerical_features
target = "quantity_sold"

# 3. Chronological 80:20 date split
unique_dates = df["date"].drop_duplicates().sort_values()

split_index = int(len(unique_dates) * 0.8)
split_date = unique_dates.iloc[split_index]

train = df[df["date"] < split_date].copy()
test = df[df["date"] >= split_date].copy()

X_train = train[features]
y_train = train[target]

X_test = test[features]
y_test = test[target]

print("\nDATASET SPLIT")
print("=" * 55)

print(f"Training records: {len(train):,}")
print(f"Testing records: {len(test):,}")

print(
    f"Training period: "
    f"{train['date'].min().date()} to "
    f"{train['date'].max().date()}"
)

print(
    f"Testing period: "
    f"{test['date'].min().date()} to "
    f"{test['date'].max().date()}"
)

unseen_products = set(test["article"]) - set(train["article"])

print(f"Unseen test products: {len(unseen_products)}")

# 4. Encode categorical features
preprocessor = ColumnTransformer(
    transformers=[
        (
            "product",
            OneHotEncoder(handle_unknown="ignore"),
            categorical_features
        ),
        (
            "numeric",
            "passthrough",
            numerical_features
        )
    ]
)

# 5. Configure Random Forest
random_forest = RandomForestRegressor(
    n_estimators=200,
    max_depth=20,
    min_samples_leaf=2,
    random_state=42,
    n_jobs=-1
)

model = Pipeline([
    ("preprocessor", preprocessor),
    ("regressor", random_forest)
])

# 6. Train model
print("\nTraining Random Forest model...")

model.fit(X_train, y_train)

print("Model training completed successfully.")

# 7. Generate predictions
rf_predictions = model.predict(X_test)

previous_day_predictions = test["lag_1"].to_numpy()

average_predictions = test[
    "rolling_mean_7"
].to_numpy()

# 8. Evaluate forecasting approaches
def evaluate(name, actual, predicted):
    return {
        "model": name,
        "MAE": mean_absolute_error(actual, predicted),
        "RMSE": np.sqrt(
            mean_squared_error(actual, predicted)
        ),
        "R2": r2_score(actual, predicted)
    }


results = pd.DataFrame([
    evaluate(
        "Previous-day baseline",
        y_test,
        previous_day_predictions
    ),
    evaluate(
        "Historical average baseline",
        y_test,
        average_predictions
    ),
    evaluate(
        "Random Forest Regression",
        y_test,
        rf_predictions
    )
])

print("\nMODEL EVALUATION")
print("=" * 55)
print(results.round(4).to_string(index=False))

results.to_csv(
    RESULTS_DIR / "model_evaluation.csv",
    index=False
)

# 9. Save trained model
joblib.dump(
    model,
    MODEL_DIR / "random_forest_model.joblib"
)

# 10. Save prediction results
predictions = test[
    ["date", "article", "quantity_sold"]
].copy()

predictions["predicted_quantity"] = rf_predictions

predictions["absolute_error"] = (
    predictions["quantity_sold"]
    - predictions["predicted_quantity"]
).abs()

predictions.to_csv(
    RESULTS_DIR / "forecast_predictions.csv",
    index=False
)

# 11. Evaluate performance by product
product_results = []

for article, group in predictions.groupby("article"):
    product_results.append({
        "article": article,
        "test_records": len(group),
        "MAE": mean_absolute_error(
            group["quantity_sold"],
            group["predicted_quantity"]
        ),
        "RMSE": np.sqrt(mean_squared_error(
            group["quantity_sold"],
            group["predicted_quantity"]
        ))
    })

pd.DataFrame(product_results).to_csv(
    RESULTS_DIR / "product_evaluation.csv",
    index=False
)

# 12. Compare model errors
ax = results.set_index("model")[
    ["MAE", "RMSE"]
].plot(
    kind="bar",
    figsize=(11, 6),
    color=["#245B42", "#A8C3A0"]
)

ax.set_title("Forecasting Model Comparison")
ax.set_ylabel("Prediction Error (Units)")
ax.set_xlabel("")
plt.xticks(rotation=15, ha="right")
plt.tight_layout()

plt.savefig(
    RESULTS_DIR / "06-model-comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# 13. Plot actual vs predicted sales
# Select highest-volume product from training data
selected_product = (
    train.groupby("article")[target]
    .sum()
    .idxmax()
)

product_predictions = predictions[
    predictions["article"] == selected_product
].sort_values("date")

if not product_predictions.empty:
    plt.figure(figsize=(13, 6))

    plt.plot(
        product_predictions["date"],
        product_predictions["quantity_sold"],
        label="Actual Sales",
        color="#245B42",
        linewidth=2
    )

    plt.plot(
        product_predictions["date"],
        product_predictions["predicted_quantity"],
        label="Predicted Sales",
        color="#D97706",
        linestyle="--",
        linewidth=2
    )

    plt.title(
        f"Actual vs Predicted Sales - {selected_product}"
    )

    plt.xlabel("Date")
    plt.ylabel("Quantity Sold")
    plt.legend()
    plt.tight_layout()

    plt.savefig(
        RESULTS_DIR / "07-actual-vs-predicted.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close()

# 14. Display sample predictions
print("\nSAMPLE PREDICTIONS")
print("=" * 55)

print(
    predictions.head(10)
    .round({
        "quantity_sold": 2,
        "predicted_quantity": 2,
        "absolute_error": 2
    })
    .to_string(index=False)
)

print("\nModel saved successfully.")
print(f"Model directory: {MODEL_DIR}")
print(f"Results directory: {RESULTS_DIR}")
print("\nRandom Forest experiment completed.")
