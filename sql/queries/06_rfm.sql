-- RFM segmentation (Recency, Frequency, Monetary)
-- Snapshot date = day after last order in dataset
WITH snapshot AS (
    SELECT MAX(order_purchase_timestamp)::date + INTERVAL '1 day' AS as_of
    FROM orders
    WHERE order_status = 'delivered'
),
customer_rfm AS (
    SELECT
        c.customer_unique_id,
        EXTRACT(DAY FROM (s.as_of - MAX(o.order_purchase_timestamp))) AS recency_days,
        COUNT(DISTINCT o.order_id) AS frequency,
        SUM(oi.price) AS monetary
    FROM orders o
    JOIN customers c ON o.customer_id = c.customer_id
    JOIN order_items oi ON o.order_id = oi.order_id
    CROSS JOIN snapshot s
    WHERE o.order_status = 'delivered'
    GROUP BY c.customer_unique_id, s.as_of
),
scored AS (
    SELECT
        customer_unique_id,
        recency_days,
        frequency,
        monetary,
        NTILE(5) OVER (ORDER BY recency_days ASC) AS r_score,
        NTILE(5) OVER (ORDER BY frequency DESC) AS f_score,
        NTILE(5) OVER (ORDER BY monetary DESC) AS m_score
    FROM customer_rfm
)
SELECT
    r_score,
    f_score,
    m_score,
    COUNT(*) AS customers,
    ROUND(AVG(monetary), 2) AS avg_monetary,
    CASE
        WHEN r_score >= 4 AND f_score >= 4 THEN 'Champions'
        WHEN r_score >= 3 AND f_score >= 3 THEN 'Loyal'
        WHEN r_score >= 4 AND f_score <= 2 THEN 'Recent'
        WHEN r_score <= 2 AND f_score >= 3 THEN 'At Risk'
        WHEN r_score <= 2 THEN 'Lost'
        ELSE 'Regular'
    END AS segment
FROM scored
GROUP BY r_score, f_score, m_score
ORDER BY customers DESC;
