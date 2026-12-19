import pandas as pd

df = pd.read_csv("data/clean_dataset.csv")
bad = df.copy()

# Error 1: Duplicate row (breaks uniqueness of order_id)
bad = pd.concat([bad, bad.iloc[[0]]], ignore_index=True)

# Error 2: Blank/null order_id (breaks not-null rule)
bad.loc[0, "order_id"] = None

# Error 3: Negative order_value (breaks >= 0 range rule)
bad.loc[1, "order_value"] = -999999

bad.to_csv("data/corrupted_dataset.csv", index=False)
print("Done! Created data/corrupted_dataset.csv with", len(bad), "rows.")