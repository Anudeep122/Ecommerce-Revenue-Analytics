# SQL Analytics in E-Commerce Revenue Analytics Project

## Why SQL Instead of Just Python?

**SQL is purpose-built for data analytics:**
- **Relational operations**: Excel at joining, filtering, aggregating across related tables
- **Performance**: Optimized for large datasets (our 463K+ records)
- **Business logic**: Complex calculations (repeat rates, CLV, cohorts) are more readable
- **Scalability**: Same queries work on millions of records
- **Standardization**: Industry-standard for analytics roles

## What Our SQL Queries Deliver

### 1. Revenue Analysis (`01_revenue.sql`)
**Business Question:** How is our revenue trending over time?
**SQL Output:** Monthly breakdown of orders, product revenue, freight revenue, GMV, and freight percentage
**Value:** Identifies seasonality, growth trends, and shipping cost impact

### 2. AOV Analysis (`02_aov.sql`) 
**Business Question:** What's the average value of each order?
**SQL Output:** Overall and monthly AOV (product-only vs total GMV)
**Value:** Pricing strategy insights and order value trends

### 3. Retention Analysis (`03_retention.sql`)
**Business Question:** Do customers come back?
**SQL Output:** Repeat customer rate (3.0%), new vs returning order breakdown
**Value:** **Critical insight** - reveals this is an acquisition-heavy marketplace, not loyalty-driven

### 4. Customer Lifetime Value (`04_clv.sql`)
**Business Question:** How much is each customer worth over time?
**SQL Output:** Individual customer lifetime spend and order frequency
**Value:** Customer segmentation and targeting strategy

### 5. Product Performance (`05_product_performance.sql`)
**Business Question:** Which categories and products drive revenue?
**SQL Output:** Category rankings by revenue, items sold, freight share
**Value:** **Inventory and marketing focus** - top 3 categories = 26% of revenue

### 6. RFM Segmentation (`06_rfm.sql`)
**Business Question:** How do we segment customers by behavior?
**SQL Output:** Recency, Frequency, Monetary scores with customer segments
**Value:** Targeted marketing campaigns based on customer behavior

### 7. Cohort Analysis (`07_cohort.sql`)
**Business Question:** How do different customer cohorts behave over time?
**SQL Output:** Customer retention by acquisition month
**Value:** Understanding long-term customer behavior patterns

### 8. Geographic & Seasonal Analysis (`08_geo_seasonality.sql`)
**Business Question:** Where and when do customers buy?
**SQL Output:** Revenue by state/city, day-of-week patterns, monthly seasonality, delivery vs review scores
**Value:** **Geographic strategy** - SP alone = 37.4% of GMV, identifies expansion opportunities

## The Power of SQL Relationships

SQL's real power comes from **joining related tables**:

```sql
-- Example: Finding which states have the most late deliveries
SELECT 
    c.customer_state,
    COUNT(*) FILTER (WHERE o.order_delivered_customer_date > o.order_estimated_delivery_date) as late_orders,
    COUNT(*) as total_orders
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
WHERE o.order_status = 'delivered'
GROUP BY c.customer_state