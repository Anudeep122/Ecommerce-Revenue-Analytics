-- Cohort analysis: first purchase month vs return months
WITH first_purchase AS (
    SELECT
        c.customer_unique_id,
        DATE_TRUNC('month', MIN(o.order_purchase_timestamp)) AS cohort_month
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id
),
cohort_orders AS (
    SELECT
        fp.customer_unique_id,
        fp.cohort_month,
        DATE_TRUNC('month', o.order_purchase_timestamp) AS order_month
    FROM first_purchase fp
    JOIN customers c ON fp.customer_unique_id = c.customer_unique_id
    JOIN orders o ON c.customer_id = o.customer_id
    WHERE o.order_status = 'delivered'
)
SELECT
    cohort_month,
    EXTRACT(YEAR FROM AGE(order_month, cohort_month)) * 12
        + EXTRACT(MONTH FROM AGE(order_month, cohort_month)) AS months_since_first,
    COUNT(DISTINCT customer_unique_id) AS customers
FROM cohort_orders
GROUP BY cohort_month, months_since_first
ORDER BY cohort_month, months_since_first;
