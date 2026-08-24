# Database Load Notes

## Prerequisites

1. PostgreSQL installed and running locally
2. Create database: `CREATE DATABASE ecommerce;`
3. Run schema: `psql -U postgres -d ecommerce -f sql/schema.sql`
4. Set connection string in `.env` or environment:

```
DATABASE_URL=postgresql://USER:PASS@localhost:5432/ecommerce
```

## Load order (respects foreign keys)

1. `customers`
2. `sellers`
3. `products`
4. `category_translation`
5. `orders`
6. `order_items`
7. `order_payments`
8. `order_reviews`

Run from project root:

```powershell
python scripts/load_to_postgres.py
```

## Important Olist notes

- Use `customer_unique_id` (not `customer_id`) for retention, CLV, RFM, cohorts
- Filter `order_status = 'delivered'` for revenue/GMV KPIs
- No product cost column exists — true profit cannot be calculated
- Geolocation table is excluded from v1 (use customer state/city instead)
