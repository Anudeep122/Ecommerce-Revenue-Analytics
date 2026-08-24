-- Average Order Value (AOV) — product revenue and GMV per order
SELECT
    ROUND(SUM(oi.price) / COUNT(DISTINCT o.order_id), 2) AS aov_product,
    ROUND(SUM(oi.price + oi.freight_value) / COUNT(DISTINCT o.order_id), 2) AS aov_gmv
FROM orders o
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered';
