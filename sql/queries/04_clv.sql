-- Customer Lifetime Value proxy (product spend per unique customer)
SELECT
    c.customer_unique_id,
    COUNT(DISTINCT o.order_id) AS orders,
    ROUND(SUM(oi.price), 2) AS lifetime_product_spend,
    ROUND(SUM(oi.price + oi.freight_value), 2) AS lifetime_gmv
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
JOIN order_items oi ON o.order_id = oi.order_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_unique_id
ORDER BY lifetime_product_spend DESC;
