
import csv
from pathlib import Path

import pandas as pd

# Define dataset paths
BASE_DIR = Path(__file__).resolve().parents[1]

RAW_FILE = BASE_DIR / "data/raw/Bakery sales.csv"
PROCESSED_DIR = BASE_DIR / "data/processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

print("RESCUEBITE - DATA PREPROCESSING")
print("=" * 50)

# 1. Read the original CSV
records = []

with RAW_FILE.open(
    "r", encoding="utf-8-sig", newline=""
) as file:
    reader = csv.reader(file)
    header = next(reader)

    for row in reader:
        if len(row) == 1:
            row = next(csv.reader(row))

        if len(row) != 7:
            raise ValueError(f"Invalid record: {row}")

        records.append(row)

columns = [
    "record_id",
    "date",
    "time",
    "ticket_number",
    "article",
    "quantity",
    "unit_price"
]

df = pd.DataFrame(records, columns=columns)

print(f"Original records: {len(df):,}")
print(f"Original columns: {len(df.columns)}")

# 2. Remove unnecessary index column
df = df.drop(columns=["record_id"])

# 3. Convert data types
df["date"] = pd.to_datetime(
    df["date"], errors="coerce"
)

df["quantity"] = pd.to_numeric(
    df["quantity"], errors="coerce"
)

df["unit_price"] = pd.to_numeric(
    df["unit_price"]
    .str.replace("€", "", regex=False)
    .str.replace(",", ".", regex=False)
    .str.strip(),
    errors="coerce"
)

df["article"] = (
    df["article"].str.strip().str.upper()
)

df["article"] = df["article"].replace("", pd.NA)

# 4. Check missing values
print("\nMissing values:")
print(df.isnull().sum())

df = df.dropna(
    subset=["date", "article", "quantity", "unit_price"]
)

# 5. Identify negative and zero quantities
negative_records = df[df["quantity"] < 0]
zero_records = df[df["quantity"] == 0]

print(
    f"\nNegative quantity records: "
    f"{len(negative_records):,}"
)
print(f"Zero quantity records: {len(zero_records):,}")

# Preserve negative records for investigation
negative_records.to_csv(
    PROCESSED_DIR / "negative_quantity_records.csv",
    index=False
)

# Retain positive sales for initial forecasting
df = df[df["quantity"] > 0].copy()

# 6. Calculate transaction sales value
df["sales_value"] = (
    df["quantity"] * df["unit_price"]
).round(2)

# 7. Sort records chronologically
df = df.sort_values(["date", "time"])

# 8. Save cleaned transaction dataset
df.to_csv(
    PROCESSED_DIR / "cleaned_bakery_sales.csv",
    index=False
)

# 9. Aggregate daily sales by product
daily_sales = (
    df.groupby(["date", "article"], as_index=False)
    .agg(
        quantity_sold=("quantity", "sum"),
        total_revenue=("sales_value", "sum")
    )
)

daily_sales["total_revenue"] = (
    daily_sales["total_revenue"].round(2)
)

daily_sales.to_csv(
    PROCESSED_DIR / "daily_product_sales.csv",
    index=False
)

# 10. Display preprocessing summary
print("\nPREPROCESSING SUMMARY")
print("=" * 50)

print(f"Cleaned records: {len(df):,}")
print(f"Unique products: {df['article'].nunique()}")
print(f"Start date: {df['date'].min().date()}")
print(f"End date: {df['date'].max().date()}")
print(f"Daily product records: {len(daily_sales):,}")
print(f"Total units sold: {df['quantity'].sum():,.0f}")

print("\nFirst five daily product records:")
print(daily_sales.head().to_string(index=False))

print("\nPreprocessing completed successfully.")
print(f"Output directory: {PROCESSED_DIR}")
