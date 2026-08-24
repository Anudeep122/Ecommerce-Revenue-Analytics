"""Run delivery performance analysis query"""
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
db_url = os.environ.get('DATABASE_URL')

# Create database connection
engine = create_engine(db_url)

# Delivery delay vs review score query
delivery_query = """
SELECT
    r.review_score,
    COUNT(*) AS reviews,
    ROUND(AVG(EXTRACT(EPOCH FROM (
        o.order_delivered_customer_date - o.order_estimated_delivery_date
    )) / 86400.0), 2) AS avg_days_vs_estimate
FROM orders o
JOIN order_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_estimated_delivery_date IS NOT NULL
GROUP BY r.review_score
ORDER BY r.review_score;
"""

print("Delivery Performance vs Review Score:")
df = pd.read_sql_query(delivery_query, engine)
print(df.to_string(index=False))

# Calculate average review scores for late vs on-time deliveries
late_vs_ontime_query = """
SELECT
    CASE
        WHEN o.order_delivered_customer_date > o.order_estimated_delivery_date THEN 'late'
        ELSE 'on_time'
    END AS delivery_status,
    ROUND(AVG(r.review_score), 2) AS avg_review_score,
    COUNT(*) AS order_count
FROM orders o
JOIN order_reviews r ON o.order_id = r.order_id
WHERE o.order_status = 'delivered'
  AND o.order_delivered_customer_date IS NOT NULL
  AND o.order_estimated_delivery_date IS NOT NULL
GROUP BY 1
ORDER BY 1;
"""

print("\n\nLate vs On-Time Delivery Review Scores:")
df2 = pd.read_sql_query(late_vs_ontime_query, engine)
print(df2.to_string(index=False))