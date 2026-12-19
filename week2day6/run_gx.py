import pandas as pd
import great_expectations as gx

expected_cols = [
    "order_id",
    "timestamp",
    "city",
    "payment_method",
    "order_value",
    "items_count",
    "sensor_temp_c",
    "order_value_capped",
]

def validate_file(csv_path: str, label: str):
    df = pd.read_csv(csv_path)

    context = gx.get_context(mode="file", project_root_dir=".")
    ds = context.data_sources.add_or_update_pandas(name="csv_source")
    asset = ds.add_dataframe_asset(name="week2_orders_asset")
    batch_def = asset.add_batch_definition_whole_dataframe(name="whole_df")

    suite = context.suites.add_or_update(
        gx.ExpectationSuite(name="week2_day6_8_expectations")
    )
    suite.expectations.clear()

    # 8 Expectations tailored to your Orders CSV
    exps = [
        # 1. Row count > 0
        gx.expectations.ExpectTableRowCountToBeBetween(min_value=1),
        # 2. Exact 8 column names exist
        gx.expectations.ExpectTableColumnsToMatchSet(column_set=expected_cols, exact_match=True),
        # 3. order_id is never blank/null
        gx.expectations.ExpectColumnValuesToNotBeNull(column="order_id"),
        # 4. order_id is unique
        gx.expectations.ExpectColumnValuesToBeUnique(column="order_id"),
        # 5. order_value is never negative
        gx.expectations.ExpectColumnValuesToBeBetween(column="order_value", min_value=0),
        # 6. items_count is at least 1
        gx.expectations.ExpectColumnValuesToBeBetween(column="items_count", min_value=1),
        # 7. payment_method is never null
        gx.expectations.ExpectColumnValuesToNotBeNull(column="payment_method"),
        # 8. order_value_capped is never negative
        gx.expectations.ExpectColumnValuesToBeBetween(column="order_value_capped", min_value=0),
    ]

    for e in exps:
        suite.add_expectation(e)

    val_def = context.validation_definitions.add_or_update(
        gx.ValidationDefinition(name=f"val_{label}", data=batch_def, suite=suite)
    )

    checkpoint = context.checkpoints.add_or_update(
        gx.Checkpoint(name=f"ckpt_{label}", validation_definitions=[val_def])
    )

    result = checkpoint.run(batch_parameters={"dataframe": df})
    context.build_data_docs()

    print(f"\n=== {label} | Overall Success: {result.success} ===")
    run_res = getattr(result, "run_results", {})
    for v_res in run_res.values():
        for r in getattr(v_res, "results", []):
            status = "PASS" if r.success else "FAIL"
            col = r.expectation_config.kwargs.get("column", "table")
            print(f"  [{status}] {r.expectation_config.type} ({col})")
            print(f"  [{status}] {r.expectation_config.type} ({col})") 

validate_file("data/clean_dataset.csv", "clean_run")
validate_file("data/corrupted_dataset.csv", "corrupted_run")