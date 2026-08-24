"""Data cleaning script for Olist E-Commerce dataset.
Cleans raw data and saves to data/cleaned/ for PostgreSQL loading.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import warnings
warnings.filterwarnings('ignore')

# Set paths
ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
CLEANED = ROOT / "data" / "cleaned"

# Create cleaned directory if it doesn't exist
CLEANED.mkdir(parents=True, exist_ok=True)

print(f"Raw data path: {RAW}")
print(f"Cleaned data path: {CLEANED}")
print("=" * 50)

# Load all raw datasets
print("Loading raw datasets...")
customers = pd.read_csv(RAW / "olist_customers_dataset.csv")
orders = pd.read_csv(RAW / "olist_orders_dataset.csv")
order_items = pd.read_csv(RAW / "olist_order_items_dataset.csv")
products = pd.read_csv(RAW / "olist_products_dataset.csv")
order_payments = pd.read_csv(RAW / "olist_order_payments_dataset.csv")
order_reviews = pd.read_csv(RAW / "olist_order_reviews_dataset.csv")
sellers = pd.read_csv(RAW / "olist_sellers_dataset.csv")
category_translation = pd.read_csv(RAW / "product_category_name_translation.csv")

print(f"Customers: {len(customers)} rows")
print(f"Orders: {len(orders)} rows")
print(f"Order items: {len(order_items)} rows")
print(f"Products: {len(products)} rows")
print(f"Order payments: {len(order_payments)} rows")
print(f"Order reviews: {len(order_reviews)} rows")
print(f"Sellers: {len(sellers)} rows")
print(f"Category translations: {len(category_translation)} rows")
print("=" * 50)

# Clean customers
print("Cleaning customers data...")
customers_clean = customers.drop_duplicates(subset=['customer_id'])
customers_clean['customer_zip_code_prefix'] = customers_clean['customer_zip_code_prefix'].fillna('unknown')
customers_clean['customer_city'] = customers_clean['customer_city'].fillna('unknown')
customers_clean['customer_state'] = customers_clean['customer_state'].fillna('unknown')
customers_clean['customer_city'] = customers_clean['customer_city'].str.strip().str.upper()
customers_clean['customer_state'] = customers_clean['customer_state'].str.strip().str.upper()
print(f"Cleaned customers: {len(customers_clean)} rows")

# Clean products
print("Cleaning products data...")
products_clean = products.drop_duplicates(subset=['product_id'])
products_clean['product_category_name'] = products_clean['product_category_name'].fillna('unknown')

# Fill missing numeric dimensions with median values
numeric_cols = ['product_name_lenght', 'product_description_lenght', 'product_photos_qty',
                'product_weight_g', 'product_length_cm', 'product_height_cm', 'product_width_cm']

for col in numeric_cols:
    median_val = products_clean[col].median()
    products_clean[col] = products_clean[col].fillna(median_val)

# Rename columns to match schema (fix spelling)
products_clean = products_clean.rename(columns={
    'product_name_lenght': 'product_name_length',
    'product_description_lenght': 'product_description_length'
})
print(f"Cleaned products: {len(products_clean)} rows")

# Clean sellers
print("Cleaning sellers data...")
sellers_clean = sellers.drop_duplicates(subset=['seller_id'])
sellers_clean['seller_zip_code_prefix'] = sellers_clean['seller_zip_code_prefix'].fillna('unknown')
sellers_clean['seller_city'] = sellers_clean['seller_city'].fillna('unknown')
sellers_clean['seller_state'] = sellers_clean['seller_state'].fillna('unknown')
sellers_clean['seller_city'] = sellers_clean['seller_city'].str.strip().str.upper()
sellers_clean['seller_state'] = sellers_clean['seller_state'].str.strip().str.upper()
print(f"Cleaned sellers: {len(sellers_clean)} rows")

# Clean category translation
print("Cleaning category translation data...")
category_translation_clean = category_translation.drop_duplicates(subset=['product_category_name'])
unknown_row = pd.DataFrame({
    'product_category_name': ['unknown'],
    'product_category_name_english': ['unknown']
})
category_translation_clean = pd.concat([category_translation_clean, unknown_row], ignore_index=True)
print(f"Cleaned category translation: {len(category_translation_clean)} rows")

# Clean orders
print("Cleaning orders data...")
orders_clean = orders.drop_duplicates(subset=['order_id'])

# Convert date columns to datetime
date_cols = ['order_purchase_timestamp', 'order_approved_at', 'order_delivered_carrier_date',
             'order_delivered_customer_date', 'order_estimated_delivery_date']

for col in date_cols:
    orders_clean[col] = pd.to_datetime(orders_clean[col], errors='coerce')

orders_clean['order_status'] = orders_clean['order_status'].fillna('unknown')

# Ensure all order_ids in orders exist in customers
valid_customers = set(customers_clean['customer_id'])
orders_clean = orders_clean[orders_clean['customer_id'].isin(valid_customers)]
print(f"Cleaned orders: {len(orders_clean)} rows")

# Clean order items
print("Cleaning order items data...")
order_items_clean = order_items.drop_duplicates(subset=['order_id', 'order_item_id'], keep='first')
order_items_clean['shipping_limit_date'] = pd.to_datetime(order_items_clean['shipping_limit_date'], errors='coerce')

# Ensure all order_ids exist in orders
valid_orders = set(orders_clean['order_id'])
order_items_clean = order_items_clean[order_items_clean['order_id'].isin(valid_orders)]

# Ensure all product_ids exist in products
valid_products = set(products_clean['product_id'])
order_items_clean = order_items_clean[order_items_clean['product_id'].isin(valid_products)]

# Ensure all seller_ids exist in sellers
valid_sellers = set(sellers_clean['seller_id'])
order_items_clean = order_items_clean[order_items_clean['seller_id'].isin(valid_sellers)]
print(f"Cleaned order items: {len(order_items_clean)} rows")

# Clean order payments
print("Cleaning order payments data...")
order_payments_clean = order_payments.drop_duplicates(subset=['order_id', 'payment_sequential'], keep='first')
order_payments_clean['payment_type'] = order_payments_clean['payment_type'].fillna('unknown')
order_payments_clean['payment_installments'] = order_payments_clean['payment_installments'].fillna(1)
order_payments_clean['payment_value'] = order_payments_clean['payment_value'].fillna(0)
order_payments_clean = order_payments_clean[order_payments_clean['order_id'].isin(valid_orders)]
print(f"Cleaned order payments: {len(order_payments_clean)} rows")

# Clean order reviews
print("Cleaning order reviews data...")
order_reviews_clean = order_reviews.copy()
order_reviews_clean['review_comment_title'] = order_reviews_clean['review_comment_title'].fillna('')
order_reviews_clean['review_comment_message'] = order_reviews_clean['review_comment_message'].fillna('')
order_reviews_clean['review_creation_date'] = pd.to_datetime(order_reviews_clean['review_creation_date'], errors='coerce')
order_reviews_clean['review_answer_timestamp'] = pd.to_datetime(order_reviews_clean['review_answer_timestamp'], errors='coerce')
order_reviews_clean = order_reviews_clean[order_reviews_clean['order_id'].isin(valid_orders)]
print(f"Cleaned order reviews: {len(order_reviews_clean)} rows")

# Save all cleaned datasets
print("=" * 50)
print("Saving cleaned datasets...")
customers_clean.to_csv(CLEANED / "customers_clean.csv", index=False)
sellers_clean.to_csv(CLEANED / "sellers_clean.csv", index=False)
products_clean.to_csv(CLEANED / "products_clean.csv", index=False)
category_translation_clean.to_csv(CLEANED / "category_translation_clean.csv", index=False)
orders_clean.to_csv(CLEANED / "orders_clean.csv", index=False)
order_items_clean.to_csv(CLEANED / "order_items_clean.csv", index=False)
order_payments_clean.to_csv(CLEANED / "order_payments_clean.csv", index=False)
order_reviews_clean.to_csv(CLEANED / "order_reviews_clean.csv", index=False)

print("All cleaned datasets saved successfully!")
print("=" * 50)

# Data quality summary
print("=== DATA QUALITY SUMMARY ===")
print(f"Customers: {len(customers_clean)} rows")
print(f"Sellers: {len(sellers_clean)} rows")
print(f"Products: {len(products_clean)} rows")
print(f"Category translations: {len(category_translation_clean)} rows")
print(f"Orders: {len(orders_clean)} rows")
print(f"Order items: {len(order_items_clean)} rows")
print(f"Order payments: {len(order_payments_clean)} rows")
print(f"Order reviews: {len(order_reviews_clean)} rows")

print("\n=== FOREIGN KEY VALIDATION ===")
print(f"Orders with valid customer_id: {orders_clean['customer_id'].isin(customers_clean['customer_id']).all()}")
print(f"Order items with valid order_id: {order_items_clean['order_id'].isin(orders_clean['order_id']).all()}")
print(f"Order items with valid product_id: {order_items_clean['product_id'].isin(products_clean['product_id']).all()}")
print(f"Order items with valid seller_id: {order_items_clean['seller_id'].isin(sellers_clean['seller_id']).all()}")
print(f"Order payments with valid order_id: {order_payments_clean['order_id'].isin(orders_clean['order_id']).all()}")
print(f"Order reviews with valid order_id: {order_reviews_clean['order_id'].isin(orders_clean['order_id']).all()}")

print("\nData cleaning complete! Ready for PostgreSQL loading.")