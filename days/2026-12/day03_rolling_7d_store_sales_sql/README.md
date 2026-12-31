# Day 03 — Store 7-Day Rolling Sales & WoW Growth (SQL)

- **Date:** 2026-12-31
- **Domain:** SQL / Retail Performance Analytics
- **Time Spent:** ~15 min

## Business Problem
Retail daily sales are noisy due to weekend spikes. Store and regional managers need a smoothed **7-day rolling average** alongside a **same-day Week-over-Week (WoW) growth %** to spot genuine demand shifts early.

## Approach & Key Logic
1. Partition by `store_id` and order by `sale_date`.
2. Compute a 7-day trailing moving average with `ROWS BETWEEN 6 PRECEDING AND CURRENT ROW`.
3. Compare each day against `LAG(net_revenue_try, 7)` (same weekday last week) and guard against zero division with `NULLIF`.

## Files
- [solution.sql](./solution.sql)

## Key Takeaway
Comparing against `LAG(..., 7)` (same weekday last week) removes weekday seasonality far more reliably than day-over-day comparisons in retail reporting.
