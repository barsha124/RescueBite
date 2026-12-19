
from pathlib import Path

import pandas as pd

# Define file paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_FILE = (
    BASE_DIR / "data/processed/daily_product_sales.csv"
)

OUTPUT_FILE = (
    BASE_DIR / "data/processed/forecasting_dataset.csv"
)

print("RESCUEBITE - FEATURE ENGINEERING")
print("=" * 50)

# 1. Load daily product sales
df = pd.read_csv(DATA_FILE, parse_dates=["date"])

df = df.sort_values(["article", "date"])

print(f"Original daily records: {len(df):,}")
print(f"Unique products: {df['article'].nunique()}")

# 2. Check missing calendar dates
all_dates = pd.date_range(
    df["date"].min(),
    df["date"].max(),
    freq="D"
)

recorded_dates = pd.DatetimeIndex(
    df["date"].unique()
)

missing_dates = all_dates.difference(recorded_dates)

print(f"\nCalendar days: {len(all_dates)}")
print(f"Recorded sales days: {len(recorded_dates)}")
print(f"Missing trading dates: {len(missing_dates)}")

# 3. Generate calendar features
df["day_of_week"] = df["date"].dt.dayofweek
df["day_of_month"] = df["date"].dt.day
df["month"] = df["date"].dt.month

df["is_weekend"] = (
    df["day_of_week"] >= 5
).astype(int)

# 4. Create historical sales lookup
sales_lookup = df.set_index(
    ["article", "date"]
)["quantity_sold"]

# Retrieve sales from exact previous calendar dates
def get_lag(days):
    keys = pd.MultiIndex.from_arrays(
        [
            df["article"],
            df["date"] - pd.Timedelta(days=days)
        ],
        names=["article", "date"]
    )

    return sales_lookup.reindex(keys).to_numpy()


# 5. Generate lag features
df["lag_1"] = get_lag(1)
df["lag_7"] = get_lag(7)
df["lag_14"] = get_lag(14)

# 6. Generate historical rolling average
# Only use dates before the prediction date
previous_sales = pd.DataFrame({
    f"day_{i}": get_lag(i)
    for i in range(1, 8)
}, index=df.index)

df["rolling_mean_7"] = previous_sales.mean(axis=1)

df["history_days_7"] = previous_sales.count(axis=1)

# 7. Inspect missing historical values
print("\nMissing feature values:")

print(
    df[
        ["lag_1", "lag_7", "lag_14", "rolling_mean_7"]
    ].isna().sum()
)

# 8. Retain records with sufficient history
df = df.dropna(
    subset=[
        "lag_1",
        "lag_7",
        "lag_14",
        "rolling_mean_7"
    ]
).copy()

df = df[df["history_days_7"] >= 4].copy()

# 9. Select forecasting columns
features = [
    "date",
    "article",
    "day_of_week",
    "day_of_month",
    "month",
    "is_weekend",
    "lag_1",
    "lag_7",
    "lag_14",
    "rolling_mean_7",
    "history_days_7",
    "quantity_sold"
]

df = df[features]

df = df.sort_values(["date", "article"])

# 10. Save forecasting dataset
df.to_csv(OUTPUT_FILE, index=False)

print("\nFEATURE ENGINEERING SUMMARY")
print("=" * 50)

print(f"Forecasting records: {len(df):,}")
print(f"Products retained: {df['article'].nunique()}")
print(f"Start date: {df['date'].min()}")
print(f"End date: {df['date'].max()}")

print("\nSample forecasting records:")
print(df.head().to_string(index=False))

print("\nFeature engineering completed successfully.")
print(f"Output file: {OUTPUT_FILE}")
