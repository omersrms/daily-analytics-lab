-- Day 01: Monthly Customer Cohort Retention (PostgreSQL / ANSI SQL)
-- Assumes table: orders(order_id, customer_id, order_date, net_amount)

WITH first_purchase AS (
    SELECT
        customer_id,
        DATE_TRUNC('month', MIN(order_date))::date AS cohort_month
    FROM orders
    GROUP BY customer_id
),
customer_activity AS (
    SELECT
        o.customer_id,
        fp.cohort_month,
        DATE_TRUNC('month', o.order_date)::date AS activity_month,
        (
            (EXTRACT(YEAR FROM DATE_TRUNC('month', o.order_date)) - EXTRACT(YEAR FROM fp.cohort_month)) * 12
            + (EXTRACT(MONTH FROM DATE_TRUNC('month', o.order_date)) - EXTRACT(MONTH FROM fp.cohort_month))
        )::int AS month_index
    FROM orders o
    JOIN first_purchase fp ON o.customer_id = fp.customer_id
),
cohort_counts AS (
    SELECT
        cohort_month,
        month_index,
        COUNT(DISTINCT customer_id) AS active_customers
    FROM customer_activity
    GROUP BY cohort_month, month_index
)
SELECT
    cohort_month,
    month_index,
    active_customers,
    MAX(CASE WHEN month_index = 0 THEN active_customers END) OVER (PARTITION BY cohort_month) AS cohort_size,
    ROUND(
        100.0 * active_customers
        / NULLIF(MAX(CASE WHEN month_index = 0 THEN active_customers END) OVER (PARTITION BY cohort_month), 0),
        2
    ) AS retention_rate_pct
FROM cohort_counts
ORDER BY cohort_month, month_index;
