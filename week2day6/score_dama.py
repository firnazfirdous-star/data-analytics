import pandas as pd

df = pd.read_csv("data/clean_dataset.csv")

print("Shape (rows, cols):", df.shape)
print("Columns:", list(df.columns))
print("\nMissing % per column:")
print((df.isna().mean() * 100).round(2))

# 1. Completeness: average non-null % across all columns
completeness = (1 - df.isna().mean().mean()) * 100

# 2. Uniqueness: % of non-duplicate full rows
uniqueness = (1 - df.duplicated().mean()) * 100

# 3. Validity: change 'id_col' to your actual ID/key column (or remove if none)
id_col = df.columns[0]
non_null_id = df[id_col].notna().mean() * 100

# 4. Consistency: placeholder check (adjust to your actual columns)
consistency = 100.0

# 5. Timeliness: fill manually based on when the CSV was last refreshed
timeliness = 90.0

# 6. Accuracy: fill manually after spot-checking ~20 rows in Excel/CSV
accuracy = 95.0

scores = {
    "Completeness": round(completeness, 2),
    "Uniqueness": round(uniqueness, 2),
    "Validity (starter)": round(non_null_id, 2),
    "Consistency (starter)": consistency,
    "Timeliness (manual)": timeliness,
    "Accuracy (manual)": accuracy,
}

print("\n--- DAMA Scores (0-100) ---")
for k, v in scores.items():
    print(f"{k}: {v}")
print("Average:", round(sum(scores.values()) / len(scores), 2))