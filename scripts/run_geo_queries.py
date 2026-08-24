"""Run geographic queries separately to get complete results"""
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os
from pathlib import Path

# Load environment variables
load_dotenv()
db_url = os.environ.get('DATABASE_URL')

# Create database connection
engine = create_engine(db_url)

# Set paths
ROOT = Path(__file__).resolve().parents[1]
QUERIES_DIR = ROOT / "sql" / "queries"
RESULTS_DIR = ROOT / "data" / "query_results"

print("Running geographic queries separately...")

# Read the geo_seasonality file
geo_query_path = QUERIES_DIR / "08_geo_seasonality.sql"
with open(geo_query_path, 'r') as f:
    full_query = f.read()

# Split by comments to get individual queries
queries = []
current_query = []
for line in full_query.split('\n'):
    if line.strip().startswith('--'):
        if current_query:
            queries.append('\n'.join(current_query))
            current_query = []
        current_query.append(line)  # Keep the comment as title
    else:
        current_query.append(line)
if current_query:
    queries.append('\n'.join(current_query))

# Execute each query separately
for i, query in enumerate(queries):
    if query.strip():
        try:
            # Extract title from comment
            lines = query.split('\n')
            title = "Query " + str(i+1)
            for line in lines:
                if line.strip().startswith('--'):
                    title = line.strip().replace('--', '').strip()
                    break
            
            print(f"\n{title}:")
            df = pd.read_sql_query(query, engine)
            print(f"  {len(df)} results")
            
            # Save to CSV with descriptive name
            safe_title = title.lower().replace(' ', '_').replace('/', '_')[:50]
            output_file = RESULTS_DIR / f"08_{safe_title}.csv"
            df.to_csv(output_file, index=False)
            print(f"  Saved to: {output_file.name}")
            
            # Show sample
            print(df.head(3).to_string(index=False))
            
        except Exception as e:
            print(f"  Error: {str(e)}")

print("\nGeographic queries complete!")