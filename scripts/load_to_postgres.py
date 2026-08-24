"""Load cleaned CSVs into PostgreSQL (run schema.sql first)."""

import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLEANED = PROJECT_ROOT / "data" / "cleaned"
SCHEMA = PROJECT_ROOT / "sql" / "schema.sql"

LOAD_ORDER = [
    ("customers_clean.csv", "customers"),
    ("sellers_clean.csv", "sellers"),
    ("products_clean.csv", "products"),
    ("category_translation_clean.csv", "category_translation"),
    ("orders_clean.csv", "orders"),
    ("order_items_clean.csv", "order_items"),
    ("order_payments_clean.csv", "order_payments"),
    ("order_reviews_clean.csv", "order_reviews"),
]


def get_engine():
    load_dotenv(PROJECT_ROOT / ".env")
    url = os.getenv(
        "DATABASE_URL",
        "postgresql://postgres:postgres@localhost:5432/ecommerce",
    )
    return create_engine(url)


def run_schema(engine) -> None:
    schema_sql = SCHEMA.read_text(encoding="utf-8")
    with engine.begin() as conn:
        conn.execute(text(schema_sql))
    print(f"Applied schema from {SCHEMA}")


def load_tables(engine) -> None:
    for filename, table in LOAD_ORDER:
        path = CLEANED / filename
        if not path.exists():
            raise FileNotFoundError(
                f"Missing {path}. Run: python scripts/clean_data.py"
            )
        df = pd.read_csv(path)
        df.to_sql(table, engine, if_exists="append", index=False, method="multi", chunksize=5000)
        print(f"Loaded {len(df):,} rows into {table}")


def main() -> None:
    engine = get_engine()
    run_schema(engine)
    load_tables(engine)
    print("\nDatabase load complete.")


if __name__ == "__main__":
    main()
