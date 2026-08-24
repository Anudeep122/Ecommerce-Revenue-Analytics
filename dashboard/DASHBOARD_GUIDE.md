# Dashboard Setup Guide

This guide walks you through creating an interactive dashboard using Power BI Desktop or Tableau Desktop connected to your PostgreSQL database.

## Prerequisites

- PostgreSQL database with Olist data (already set up)
- Power BI Desktop (free) OR Tableau Desktop (paid)
- Database credentials from your `.env` file

## Power BI Desktop Setup

### 1. Install Power BI Desktop
- Download from: https://www.microsoft.com/en-us/download/details.aspx?id=58494
- Install and launch Power BI Desktop

### 2. Connect to PostgreSQL
1. In Power BI, click "Get Data" → "Database" → "PostgreSQL database"
2. Enter server details:
   - **Server:** `localhost`
   - **Database:** `ecommerce`
   - **Username:** `postgres`
   - **Password:** `Anudeep1225`
3. Click "Connect" and trust the certificate if prompted

### 3. Recommended Dashboard Layout

#### Page 1: Executive Overview
- **KPI Cards:**
  - Total GMV: $15.4M
  - Total Orders: 99,441
  - Repeat Customer Rate: 3.0%
  - Average Review Score: 4.0

- **Key Visuals:**
  - Monthly GMV trend line chart
  - Revenue by category donut chart
  - Revenue by state map or bar chart
  - Delivery performance gauge

#### Page 2: Product & Category Analysis
- **Visuals:**
  - Category performance matrix (revenue, items sold, freight share)
  - Top 20 products table
  - Category AOV comparison
  - Freight share by category scatter plot

#### Page 3: Customer & Retention
- **Visuals:**
  - New vs returning customers trend
  - Customer lifetime value distribution
  - RFM segment analysis
  - Cohort retention heatmap

#### Page 4: Geographic & Seasonal
- **Visuals:**
  - Brazil state map with GMV bubbles
  - Day-of-week purchase pattern
  - Monthly seasonality comparison
  - Top cities by revenue table

#### Page 5: Operations & Delivery
- **Visuals:**
  - Delivery vs estimated delivery scatter
  - Review score distribution by delivery status
  - Late delivery rate by state
  - Review sentiment analysis

### 4. Power BI DAX Measures

Create these measures for advanced calculations:

```dax
// Revenue Measures
Total GMV = SUM(order_items[price]) + SUM(order_items[freight_value])
Total Product Revenue = SUM(order_items[price])
Total Freight Revenue = SUM(order_items[freight_value])
Freight Share % = DIVIDE([Total Freight Revenue], [Total GMV])

// Customer Measures
Total Customers = DISTINCTCOUNT(customers[customer_unique_id])
Repeat Customers = COUNTX(FILTER(VALUES(customers[customer_unique_id]), 
    CALCULATE(COUNT(orders[order_id])) > 1), [customer_unique_id])
Repeat Rate % = DIVIDE([Repeat Customers], [Total Customers])

// Order Measures
Total Orders = COUNT(orders[order_id])
AOV = DIVIDE([Total GMV], [Total Orders])
AOV Product = DIVIDE([Total Product Revenue], [Total Orders])

// Delivery Measures
Late Orders = COUNTX(FILTER(orders, 
    orders[order_delivered_customer_date] > orders[order_estimated_delivery_date]), 
    orders[order_id])
Late Delivery Rate = DIVIDE([Late Orders], [Total Orders])
Avg Review Score = AVERAGE(order_reviews[review_score])
```

## Tableau Desktop Setup

### 1. Install Tableau Desktop
- Download from: https://www.tableau.com/products/desktop
- Install and launch Tableau Desktop

### 2. Connect to PostgreSQL
1. In Tableau, click "Connect" → "To a Server" → "PostgreSQL"
2. Enter connection details:
   - **Server:** `localhost`
   - **Port:** `5432`
   - **Database:** `ecommerce`
   - **Authentication:** Username and Password
   - **Username:** `postgres`
   - **Password:** `Anudeep1225`
3. Click "Sign In"

### 3. Recommended Tableau Dashboard Structure

#### Dashboard 1: Executive Summary
- **Size:** 1200x800
- **Sheets:**
  - Monthly Revenue Trend (Line chart)
  - Category Revenue (Treemap)
  - State Performance (Map)
  - Key KPIs (Big number tiles)

#### Dashboard 2: Product Performance
- **Size:** 1200x800
- **Sheets:**
  - Category Performance (Bar chart with metrics)
  - Top Products (Highlight table)
  - Freight Analysis (Scatter plot)
  - AOV by Category (Box plot)

#### Dashboard 3: Customer Insights
- **Size:** 1200x800
- **Sheets:**
  - Customer Segments (Pie chart)
  - CLV Distribution (Histogram)
  - Cohort Analysis (Heatmap)
  - Retention Curve (Line chart)

### 4. Tableau Calculated Fields

Create these calculated fields:

```tableau
// Revenue Calculations
[GMV] = [price] + [freight_value]
[Freight Share] = [freight_value] / [GMV]

// Customer Calculations
[Is Repeat Customer] = {FIXED [customer_unique_id]: COUNTD([order_id])} > 1
[Repeat Rate] = SUM([Is Repeat Customer]) / COUNTD([customer_unique_id])

// Delivery Calculations
[Is Late Delivery] = [order_delivered_customer_date] > [order_estimated_delivery_date]
[Days Late] = DATEDIFF('day', [order_estimated_delivery_date], [order_delivered_customer_date])
```

## Data Refresh

### Power BI
- Set up scheduled refresh in Power BI Service (requires Pro license)
- Or manually refresh by clicking "Refresh" in Power BI Desktop

### Tableau
- Use Tableau Server/Online for scheduled refreshes
- Or manually refresh by clicking "Refresh All Data"

## Publishing

### Power BI
1. Save the `.pbix` file to the `dashboard/` folder
2. Publish to Power BI Service (workspace: "E-Commerce Analytics")
3. Share with stakeholders

### Tableau
1. Save the `.twbx` file to the `dashboard/` folder
2. Publish to Tableau Server/Online
3. Share with stakeholders

## Troubleshooting

### Connection Issues
- Verify PostgreSQL service is running
- Check firewall settings for port 5432
- Ensure `.env` credentials are correct

### Performance Issues
- Use data source filtering for large datasets
- Create appropriate indexes in PostgreSQL
- Consider using aggregated tables for summary views

### Data Accuracy
- Always filter to `order_status = 'delivered'` for GMV calculations
- Use `customer_unique_id` for customer-level analysis
- Note incomplete months (Sept 2016, partial Aug 2018)

## Next Steps

1. Build the dashboard following the specifications above
2. Add company branding and styling
3. Test all calculations against the SQL query results
4. Create screenshots for the README
5. Record a 2-3 minute walkthrough video