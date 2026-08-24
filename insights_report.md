# Business Insights Report

> Fill in numbers after running SQL queries and building the dashboard.
> Replace `[TBD]` placeholders with your actual results.

## Executive Summary

Analysis of Olist marketplace data (2016–2018) covering 99,441 orders across Brazil with total GMV of $15.4M. Key findings show strong revenue concentration (top 3 categories = 26%, top 3 states = 62.5%), extremely low repeat purchase rate (3%), and significant impact of delivery performance on customer satisfaction (late deliveries = 2.57 avg rating vs 4.29 for on-time).

---

## Key Findings

### 1. Revenue Concentration by Category

**Finding:** `health_beauty` category drives `9.33%` of product revenue, followed by `watches_gifts` (8.85%) and `bed_bath_table` (7.77%).

**Implication:** Focus marketing and inventory on top categories; investigate underperforming categories for margin or demand issues.

**Recommendation:** Allocate `70%` of promotional budget to top 3 categories by GMV (health_beauty, watches_gifts, bed_bath_table).

---

### 2. Low Repeat Purchase Rate

**Finding:** Only `3.0%` of customers made more than one delivered order (2,801 repeat customers out of 93,358 total).

**Implication:** Olist behaves like a transactional marketplace — acquisition-heavy, not loyalty-driven.

**Recommendation:** Launch post-purchase email campaigns for categories with high AOV; test loyalty incentives for customers with 1 prior order in last 90 days.

---

### 3. Geographic Concentration

**Finding:** States SP, RJ, and MG account for `62.5%` of GMV. São Paulo alone represents `37.4%` of total GMV.

**Implication:** Revenue is geographically concentrated — expansion or logistics optimization in other states is an opportunity.

**Recommendation:** Pilot regional shipping promotions in underrepresented high-population states (e.g., BA, RS, PR).

---

### 4. Freight vs Product Revenue

**Finding:** Freight represents `14.26%` of total GMV, with higher rates in heavy/bulky categories like furniture_decor (19.1%) and construction_tools_construction (19.5%).

**Implication:** Shipping cost sensitivity may affect conversion and satisfaction in furniture and large-item categories.

**Recommendation:** Review freight subsidies for top categories; correlate freight ratio with review scores.

---

### 5. Delivery Performance & Reviews

**Finding:** Orders delivered late (after estimated date) have average review score of `2.57` vs `4.29` for on-time orders. 5-star reviews are associated with deliveries 12.7 days early on average, while 1-star reviews correlate with deliveries 3.4 days late.

**Implication:** Delivery reliability directly impacts customer satisfaction.

**Recommendation:** Prioritize carrier SLA improvements for sellers/states with highest late-delivery rates.

---

## Limitations

- No product cost data — true profit margins cannot be calculated
- No marketing spend — CAC cannot be computed
- Dataset ends Sep 2018 — incomplete months at boundaries should be excluded from trend analysis
- `customer_id` is order-level; all retention metrics use `customer_unique_id`

---

## Additional Key Metrics

- **Total GMV:** $15,419,773.75
- **Average Order Value (AOV):** $159.83 (product: $137.04, freight: $22.79)  
- **Total Orders:** 99,441 (delivered)
- **Total Customers:** 93,358 unique customers
- **Freight Share of GMV:** 14.26%
- **Top Product Category:** health_beauty ($1.41M GMV)
- **Top State:** São Paulo ($5.77M GMV, 37.4% of total)
- **Peak Order Month:** November 2017 ($1.15M GMV)
- **Average Review Score:** 4.0 (across all reviews)

---

## Next Steps

1. ✅ Build Power BI dashboard connected to PostgreSQL
2. ✅ Replace all `[TBD]` values with query results
3. Add dashboard screenshots to README
4. Record 2–3 min walkthrough video for portfolio
