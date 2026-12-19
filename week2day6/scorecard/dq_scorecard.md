# Data Quality Scorecard — Week 2 Dataset (Orders)

- **Dataset:** `data/clean_dataset.csv`
- **Columns (8):** `order_id`, `timestamp`, `city`, `payment_method`, `order_value`, `items_count`, `sensor_temp_c`, `order_value_capped`[span_2](start_span)[span_2](end_span)[span_3](start_span)[span_3](end_span)
- **Date:** 2026-12-19
- **Overall Average:** `97.5` / 100[span_4](start_span)[span_4](end_span)

| DAMA Dimension | Score | Evidence |
| :--- | :---: | :--- |
| Completeness | 100.0 | 0.0% missing across all 8 columns[span_5](start_span)[span_5](end_span)[span_6](start_span)[span_6](end_span) |
| Uniqueness | 100.0 | No duplicate rows detected in starter check[span_7](start_span)[span_7](end_span)[span_8](start_span)[span_8](end_span) |
| Validity | 100.0 | Starter `order_id` check passed[span_9](start_span)[span_9](end_span)[span_10](start_span)[span_10](end_span) |
| Consistency | 100.0 | Starter check passed; verify `order_value_capped` rule[span_11](start_span)[span_11](end_span)[span_12](start_span)[span_12](end_span) |
| Timeliness | 90.0 | Manual SLA check[span_13](start_span)[span_13](end_span)[span_14](start_span)[span_14](end_span) |
| Accuracy | 95.0 | Manual spot-check score[span_15](start_span)[span_15](end_span) |

## Great Expectations Validation
- **Clean run:** PASS
- **Corrupted run:** FAIL (caught duplicate row, null `order_id`, out-of-range value)
- **HTML Report:** `gx/uncommitted/data_docs/local_site/index.html`

## PII & Privacy Classification
- **Direct PII:** None detected in current columns[span_16](start_span)[span_16](end_span)[span_17](start_span)[span_17](end_span).
- **Quasi-identifiers:** `city` (bucket/generalize if needed for regional reporting)[span_18](start_span)[span_18](end_span)[span_19](start_span)[span_19](end_span).
- **Join / entity keys:** `order_id` (keep for internal joins; HMAC-SHA256 token if shared externally)[span_20](start_span)[span_20](end_span)[span_21](start_span)[span_21](end_span).

## Top 3 Improvements
1. Block BI dashboard refresh automatically when Great Expectations fails.
2. Add strict range/type expectations for `order_value`, `items_count`, and `sensor_temp_c`[span_22](start_span)[span_22](end_span)[span_23](start_span)[span_23](end_span).
3. Document the capping formula for `order_value_capped` so BI consumers do not misread it[span_24](start_span)[span_24](end_span)[span_25](start_span)[span_25](end_span).
