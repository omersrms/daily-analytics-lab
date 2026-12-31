-- Day 03: Store-Level 7-Day Rolling Sales Average & Week-over-Week Growth (ANSI / PostgreSQL)
-- Assumes table: daily_store_sales(store_id, sale_date, net_revenue_try)

WITH rolling_metrics AS (
    SELECT
        store_id,
        sale_date,
        net_revenue_try,
        ROUND(
            AVG(net_revenue_try) OVER (
                PARTITION BY store_id
                ORDER BY sale_date
                ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
            ),
            2
        ) AS rolling_7d_avg_try,
        LAG(net_revenue_try, 7) OVER (
            PARTITION BY store_id
            ORDER BY sale_date
        ) AS same_day_last_week_try
    FROM daily_store_sales
)
SELECT
    store_id,
    sale_date,
    net_revenue_try,
    rolling_7d_avg_try,
    same_day_last_week_try,
    ROUND(
        100.0 * (net_revenue_try - same_day_last_week_try) / NULLIF(same_day_last_week_try, 0),
        2
    ) AS wow_growth_pct
FROM rolling_metrics
ORDER BY store_id, sale_date;
