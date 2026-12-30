# Day 01 — Monthly Customer Cohort Retention Matrix (SQL)

- **Date:** 2026-12-30
- **Domain:** SQL / CRM Analytics
- **Time Spent:** ~20 min

## Business Problem
Measure how effectively newly acquired customers return in Months 1, 2, and 3 after their first purchase, segmented by acquisition cohort month.

## Approach & Key Logic
1. Identify each customer's first transaction month (`cohort_month`).
2. Join back to all customer transactions and compute `months_since_first` (`month_index`).
3. Aggregate active unique buyers per `(cohort_month, month_index)` and divide by `month_index = 0` cohort size using a window function (`FIRST_VALUE` or `MAX`).

## Files
- [solution.sql](./solution.sql)

## Key Takeaway
Computing cohort size inline with `MAX(active_customers) OVER (PARTITION BY cohort_month)` keeps retention rate calculation concise and avoids an extra self-join.
