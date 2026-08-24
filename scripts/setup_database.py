"""Create ecommerce database and run schema.sql"""
import psycopg2
from psycopg2 import sql
from pathlib import Path
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()
db_url = os.environ.get('DATABASE_URL')

# Parse the connection string to get components without database name
# Format: postgresql://user:password@host:port/database
parts = db_url.replace('postgresql://', '').split('/')
base_url = parts[0]  # user:password@host:port
db_name = parts[1] if len(parts) > 1 else 'ecommerce'

# Connect to default postgres database to create ecommerce database
conn_string = f"postgresql://{base_url}/postgres"

print(f"Connecting to PostgreSQL to create database '{db_name}'...")
conn = psycopg2.connect(conn_string)
conn.autocommit = True
cursor = conn.cursor()

# Check if database exists
cursor.execute(sql.SQL("SELECT 1 FROM pg_database WHERE datname = {}").format(sql.Literal(db_name)))
exists = cursor.fetchone()

if exists:
    print(f"Database '{db_name}' already exists.")
else:
    # Create database
    cursor.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(db_name)))
    print(f"Database '{db_name}' created successfully.")

cursor.close()
conn.close()

# Now connect to the ecommerce database and run schema
print(f"Connecting to database '{db_name}' to run schema...")
conn = psycopg2.connect(db_url)
conn.autocommit = True
cursor = conn.cursor()

# Read and execute schema.sql
schema_path = Path(__file__).resolve().parents[1] / "sql" / "schema.sql"
with open(schema_path, 'r') as f:
    schema_sql = f.read()

print("Executing schema.sql...")
cursor.execute(schema_sql)
print("Schema executed successfully!")

cursor.close()
conn.close()
print("Database setup complete!")