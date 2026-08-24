"""Clean Olist raw CSVs and write to data/cleaned/."""

from pathlib import Path

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
RAW = PROJECT_ROOT / "data" / "raw"
OUT = PROJECT_ROOT / "data" / "cleaned"


def load_raw() -> dict[str, pd.DataFrame]:
    return {
        "customers": pd.read_csv(RAW / "olist_customers_dataset.csv"),
        "orders": pd.read_csv(RAW / "olist_orders_dataset.csv"),
        "items": pd.read_csv(RAW / "olist_order_items_dataset.csv"),
        "products": pd.read_csv(RAW / "olist_products_dataset.csv"),
        "payments": pd.read_csv(RAW / "olist_order_payments_dataset.csv"),
        "reviews": pd.read_csv(RAW / "olist_order_reviews_dataset.csv"),
        "sellers": pd.read_csv(RAW / "olist_sellers_dataset.csv"),
        "cat_tr": pd.read_csv(RAW / "product_category_name_translation.csv"),
    }


def clean_dataframes(dfs: dict[str, pd.DataFrame]) -> dict[str, pd.DataFrame]:
    customers = dfs["customers"].copy()
    orders = dfs["orders"].copy()
    items = dfs["items"].copy()
    products = dfs["products"].copy()
    payments = dfs["payments"].copy()
    reviews = dfs["reviews"].copy()
    sellers = dfs["sellers"].copy()
    cat_tr = dfs["cat_tr"].copy()

    order_ts_cols = [
        "order_purchase_timestamp",
        "order_approved_at",
        "order_delivered_carrier_date",
        "order_delivered_customer_date",
        "order_estimated_delivery_date",
    ]
    for col in order_ts_cols:
        orders[col] = pd.to_datetime(orders[col], errors="coerce")

    items["shipping_limit_date"] = pd.to_datetime(
        items["shipping_limit_date"], errors="coerce"
    )
    reviews["review_creation_date"] = pd.to_datetime(
        reviews["review_creation_date"], errors="coerce"
    )
    reviews["review_answer_timestamp"] = pd.to_datetime(
        reviews["review_answer_timestamp"], errors="coerce"
    )

    products = products.rename(
        columns={
            "product_name_lenght": "product_name_length",
            "product_description_lenght": "product_description_length",
        }
    )

    customers["customer_city"] = customers["customer_city"].str.strip().str.lower()
    customers["customer_state"] = customers["customer_state"].str.strip().str.upper()
    sellers["seller_city"] = sellers["seller_city"].str.strip().str.lower()
    sellers["seller_state"] = sellers["seller_state"].str.strip().str.upper()

    products["product_category_name"] = products["product_category_name"].fillna(
        "unknown"
    )

    customers["customer_zip_code_prefix"] = (
        customers["customer_zip_code_prefix"].astype(str).str.zfill(5)
    )
    sellers["seller_zip_code_prefix"] = (
        sellers["seller_zip_code_prefix"].astype(str).str.zfill(5)
    )

    return {
        "customers": customers,
        "orders": orders,
        "items": items,
        "products": products,
        "payments": payments,
        "reviews": reviews,
        "sellers": sellers,
        "cat_tr": cat_tr,
    }


def print_quality_report(
    raw: dict[str, pd.DataFrame], cleaned: dict[str, pd.DataFrame]
) -> None:
    orders = cleaned["orders"]
    items = cleaned["items"]
    payments = cleaned["payments"]
    reviews = cleaned["reviews"]
    products = cleaned["products"]

    print("=== Data Quality Report ===")
    print(f"customers rows: {len(cleaned['customers']):,}")
    print(f"orders rows: {len(orders):,}")
    print(f"order_items rows: {len(items):,}")
    print(f"products rows: {len(products):,}")
    print(f"payments rows: {len(payments):,}")
    print(f"reviews rows: {len(reviews):,}")
    print(f"sellers rows: {len(cleaned['sellers']):,}")
    print()
    print(f"orphan items: {(~items['order_id'].isin(orders['order_id'])).sum()}")
    print(f"orphan payments: {(~payments['order_id'].isin(orders['order_id'])).sum()}")
    print(f"negative prices: {(items['price'] < 0).sum()}")
    print(f"dup order_id: {orders['order_id'].duplicated().sum()}")
    print(f"dup review_id: {reviews['review_id'].duplicated().sum()}")
    print(f"null categories: {(products['product_category_name'] == 'unknown').sum()}")
    print(f"order statuses:\n{orders['order_status'].value_counts().to_string()}")


def save_cleaned(dfs: dict[str, pd.DataFrame]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    mapping = {
        "customers": "customers_clean.csv",
        "orders": "orders_clean.csv",
        "items": "order_items_clean.csv",
        "products": "products_clean.csv",
        "payments": "order_payments_clean.csv",
        "reviews": "order_reviews_clean.csv",
        "sellers": "sellers_clean.csv",
        "cat_tr": "category_translation_clean.csv",
    }
    for key, filename in mapping.items():
        dfs[key].to_csv(OUT / filename, index=False)
        print(f"Saved {OUT / filename}")


def main() -> None:
    raw = load_raw()
    cleaned = clean_dataframes(raw)
    print_quality_report(raw, cleaned)
    save_cleaned(cleaned)
    print("\nCleaning complete.")


if __name__ == "__main__":
    main()
