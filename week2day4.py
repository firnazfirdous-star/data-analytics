import numpy as np
import pandas as pd

data = {
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "timestamp": pd.date_range("2026-12-01 09:00", periods=10, freq="h"),
    "city": [
        "Bengaluru", " bengaluru ", "Mumbai", "CHENNAI", "mumbai",
        None, "Delhi", "delhi ", "Bengaluru", "Mumabi"
    ],
    "payment_method": [
        "UPI", "upi", "Card", None, "UPI",
        "Cash", "card ", "UPI", "COD", "upi"
    ],
    "order_value": [
        1200.0, 1450.0, np.nan, 1100.0, 1600.0,
        1350.0, 95000.0, 1500.0, np.nan, 1250.0
    ],
    "items_count": [
        2, 3, 2, 1, np.nan,
        2, 4, 3, 2, 1
    ],
    "sensor_temp_c": [
        24.1, np.nan, np.nan, 25.0, 24.8,
        25.3, np.nan, 24.9, 25.1, 24.7
    ],
}
df = pd.DataFrame(data)
clean_df = df.copy()

missing_counts = clean_df.isnull().sum()
missing_pct = (clean_df.isnull().mean() * 100).round(2)
missing_summary = pd.DataFrame({"missing_count": missing_counts, "missing_pct": missing_pct})
print("=== Missing Values ===")
print(missing_summary[missing_summary["missing_count"] > 0])

typo_map = {
    "mumabi": "Mumbai",
    "cod": "Cash",
}

for col in ["city", "payment_method"]:
    s = clean_df[col].astype("string").str.strip().str.lower()
    s = s.replace(typo_map)
    # Title-case cities; keep acronyms like UPI uppercase
    if col == "city":
        clean_df[col] = s.str.title()
    else:
        clean_df[col] = s.replace({"upi": "UPI", "card": "Card", "cash": "Cash"})

        clean_df["sensor_temp_c"] = clean_df.sort_values("timestamp")["sensor_temp_c"].ffill()

        order_median = clean_df["order_value"].median()
clean_df["order_value"] = clean_df["order_value"].fillna(order_median)

items_mean = round(clean_df["items_count"].mean(), 2)
clean_df["items_count"] = clean_df["items_count"].fillna(items_mean)

for col in ["city", "payment_method"]:
    mode_val = clean_df[col].mode(dropna=True)[0]
    clean_df[col] = clean_df[col].fillna(mode_val)

    Q1 = clean_df["order_value"].quantile(0.25)
Q3 = clean_df["order_value"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outlier_mask = (clean_df["order_value"] < lower_bound) | (clean_df["order_value"] > upper_bound)
print(f"\nIQR bounds for order_value: [{lower_bound:.2f}, {upper_bound:.2f}]")
print("Flagged outliers:\n", clean_df.loc[outlier_mask, ["order_id", "order_value"]])

clean_df["order_value_capped"] = clean_df["order_value"].clip(lower=lower_bound, upper=upper_bound)

# Option B: Remove outlier rows (uncomment if dropping is preferred)
# clean_df = clean_df[~outlier_mask].copy()

print("\n=== Remaining Missing Values ===")
print(clean_df.isnull().sum())


from pathlib import Path

out_dir = Path("week-2/day-4")
out_dir.mkdir(parents=True, exist_ok=True)

# 1. Save cleaned dataset
csv_path = out_dir / "cleaned_dataset.csv"
clean_df.to_csv(csv_path, index=False)


comparison = pd.DataFrame({
    "column": df.columns,
    "missing_before": [int(df[c].isnull().sum()) for c in df.columns],
    "missing_after": [int(clean_df[c].isnull().sum()) for c in df.columns],
    "unique_before": [int(df[c].nunique(dropna=True)) for c in df.columns],
    "unique_after": [int(clean_df[c].nunique(dropna=True)) for c in df.columns],
})




"""
Data Quality Log

| Step / Column | Issue Detected | Action Taken | Rationale | Rows Affected |
| :--- | :--- | :--- | :--- | :--- |
| city, payment_method | Leading/trailing spaces, mixed casing, typos (Mumabi, COD) | Trim, lowercase, map typos, normalize casing | Prevent duplicate category splits in groupbys | Multiple (incl. order_id 102, 104, 107, 108, 110) |
| sensor_temp_c | Missing hourly readings | Forward-fill (ffill) ordered by timestamp | Preserve temporal continuity | 3 rows |
| order_value | Missing values (NaN) | Median imputation | Robust to right skew | 2 rows (103, 109) |
| items_count | Missing count (NaN) | Mean imputation | Small, balanced discrete count | 1 row (105) |
| city, payment_method | Missing categories | Mode imputation | Retain rows with dominant category | 1 row each (106, 104) |
| order_value | Extreme high value (95000.0 outside IQR fence) | Capped to IQR upper_bound (order_value_capped) | Avoid dropping valid-looking record while limiting leverage | 1 row (107) |
"""