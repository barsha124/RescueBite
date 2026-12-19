
from pathlib import Path

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Define paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_FILE = (
    BASE_DIR / "data/processed/cleaned_bakery_sales.csv"
)

RESULTS_DIR = BASE_DIR / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_FILE, parse_dates=["date"])

print("RESCUEBITE - EXPLORATORY DATA ANALYSIS")
print("=" * 50)

# RescueBite visual theme
sns.set_theme(style="whitegrid")

GREEN = "#245B42"

# Helper function to save graphs
def save_graph(filename):
    plt.tight_layout()
    plt.savefig(
        RESULTS_DIR / filename,
        dpi=300,
        bbox_inches="tight"
    )
    plt.close()
    print(f"Generated: {filename}")


# 1. Top 10 products by quantity sold
top_products = (
    df.groupby("article")["quantity"]
    .sum()
    .nlargest(10)
)

plt.figure(figsize=(11, 6))

top_products.sort_values().plot(
    kind="barh", color=GREEN
)

plt.title("Top 10 Best-Selling Bakery Products")
plt.xlabel("Total Quantity Sold")
plt.ylabel("Product")

save_graph("01-top-10-products.png")


# 2. Monthly sales trend
monthly_sales = (
    df.set_index("date")["quantity"]
    .resample("MS")
    .sum()
)

plt.figure(figsize=(12, 5))

monthly_sales.plot(
    color=GREEN,
    marker="o",
    linewidth=2
)

plt.title("Monthly Bakery Sales Trend")
plt.xlabel("Month")
plt.ylabel("Total Quantity Sold")

save_graph("02-monthly-sales-trend.png")


# 3. Average daily sales by weekday
daily_sales = (
    df.groupby("date")["quantity"]
    .sum()
)

weekday_sales = daily_sales.groupby(
    daily_sales.index.day_name()
).mean()

weekday_order = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday",
    "Sunday"
]

weekday_sales = weekday_sales.reindex(
    weekday_order
)

plt.figure(figsize=(10, 5))

weekday_sales.plot(
    kind="bar", color=GREEN
)

plt.title("Average Daily Sales by Weekday")
plt.xlabel("Day of the Week")
plt.ylabel("Average Quantity Sold")
plt.xticks(rotation=30)

save_graph("03-sales-by-weekday.png")


# 4. Sales by hour
df["hour"] = pd.to_datetime(
    df["time"],
    format="%H:%M",
    errors="coerce"
).dt.hour

hourly_sales = (
    df.groupby("hour")["quantity"]
    .sum()
)

plt.figure(figsize=(10, 5))

hourly_sales.plot(
    kind="bar", color=GREEN
)

plt.title("Bakery Sales by Hour")
plt.xlabel("Hour of the Day")
plt.ylabel("Total Quantity Sold")
plt.xticks(rotation=0)

save_graph("04-sales-by-hour.png")


# 5. Daily sales trend
plt.figure(figsize=(13, 5))

daily_sales.plot(
    color="#A8C3A0",
    alpha=0.8,
    label="Daily Sales"
)

daily_sales.rolling(7).mean().plot(
    color=GREEN,
    linewidth=2,
    label="7 Recorded-Day Moving Average"
)

plt.title("Historical Daily Bakery Sales")
plt.xlabel("Date")
plt.ylabel("Quantity Sold")
plt.legend()

save_graph("05-daily-sales-trend.png")


# Display analysis summary
print("\nEDA SUMMARY")
print("=" * 50)

print(f"Total products: {df['article'].nunique()}")
print(f"Recorded sales days: {len(daily_sales)}")

print(
    f"Average daily sales: "
    f"{daily_sales.mean():.2f} units"
)

print(f"Best-selling product: {top_products.idxmax()}")

print(
    f"Best-selling product quantity: "
    f"{top_products.max():,.0f}"
)

print(f"Busiest weekday: {weekday_sales.idxmax()}")
print(f"Peak sales hour: {int(hourly_sales.idxmax())}:00")

print("\nTop 10 products:")
print(top_products.to_string())

print("\nAverage sales by weekday:")
print(weekday_sales.round(2).to_string())

print("\nExploratory data analysis completed.")
print(f"Graphs saved to: {RESULTS_DIR}")
