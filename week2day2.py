import pandas as pd

customers = pd.DataFrame({
    "customer_id": [1, 2, 3],
    "name": ["Alice", "Bob", "Charlie"]
})

orders = pd.DataFrame({
    "order_id": [101, 102, 103],
    "customer_id": [2, 3, 4],
    "amount": [250, 400, 150]
})

# 1. Inner join: only matching keys in both (customer_id 2, 3)
inner_df = pd.merge(customers, orders, on="customer_id", how="inner")

# 2. Left join: all rows from left + matching from right (customer_id 1, 2, 3)
left_df = pd.merge(customers, orders, on="customer_id", how="left")

# 3. Right join: all rows from right + matching from left (customer_id 2, 3, 4)
right_df = pd.merge(customers, orders, on="customer_id", how="right")

# 4. Outer join: all rows from both, NaN where missing (customer_id 1, 2, 3, 4)
outer_df = pd.merge(customers, orders, on="customer_id", how="outer")

# 5. Cross join: Cartesian product of all rows (3 x 3 = 9 rows)
cross_df = pd.merge(customers, orders, how="cross")

sales = pd.DataFrame({
    "region": ["North", "North", "South", "South", "North"],
    "product": ["Laptop", "Mouse", "Laptop", "Mouse", "Laptop"],
    "revenue": [1200, 50, 1300, 60, 1100],
    "units": [1, 2, 1, 3, 1]
})

pivot = pd.pivot_table(
    sales,
    values="revenue",
    index="region",
    columns="product",
    aggfunc="sum",
    fill_value=0,
    margins=True,          # adds row/column totals
    margins_name="Total"
)
print(pivot)

wide_df = pd.DataFrame({
    "product": ["Laptop", "Mouse"],
    "Q1_sales": [5000, 800],
    "Q2_sales": [6200, 950],
    "Q3_sales": [5800, 1100]
})

long_df = pd.melt(
    wide_df,
    id_vars=["product"],                                # columns to keep fixed
    value_vars=["Q1_sales", "Q2_sales", "Q3_sales"],    # columns to unpivot
    var_name="quarter",                                 # name for former column headers
    value_name="sales"                                  # name for values
)
print(long_df)

raw_sales = pd.DataFrame({
    "region": ["North", "South", "North", "East", "South"],
    "product": ["Laptop", "Laptop", "Mouse", "Laptop", "Mouse"],
    "revenue": [1200, 1300, 50, None, 60],
    "units": [1, 1, 2, 2, 3]
})

result = (
    raw_sales
    .dropna(subset=["revenue"])                                      # 1. Remove missing revenue
    .query("units >= 1 and region != 'East'")                        # 2. Filter rows
    .assign(unit_price=lambda df: df["revenue"] / df["units"])       # 3. Add calculated column
    .groupby(["region", "product"], as_index=False)                  # 4. Group data
    .agg(total_revenue=("revenue", "sum"), avg_price=("unit_price", "mean"))
    .sort_values("total_revenue", ascending=False)                   # 5. Sort output
    .reset_index(drop=True)                                          # 6. Clean index
)
print(result)
