# Dashboard (Phase 5)

Connect **Power BI Desktop** or **Tableau** to PostgreSQL (`ecommerce`), not to the CSVs.

## Suggested pages

1. **Executive Overview** — GMV, product revenue, orders, AOV, MoM growth (4–6 KPI cards + monthly trend).
2. **Customer Insights** — repeat rate, new vs returning orders, CLV distribution, RFM segments.
3. **Product Performance** — revenue by English category (bar/treemap), freight share of GMV.
4. **Sales Trends** — month/day-of-week, GMV by customer state.

## Design

- Slicers: purchase date range, order status (default `delivered`), category, state.
- Green = growth, red = decline.
- Incomplete months (late 2016, Sep 2018) should be flagged, not treated as a crash.

Save your `.pbix` or `.twbx` here locally. Screenshots go in `README.md` for GitHub.
