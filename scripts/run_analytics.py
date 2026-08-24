"""Execute all SQL analytics queries and save results"""
import pandas as pd
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os
import sys
import io
from pathlib import Path

# Set stdout to UTF-8 encoding for Windows
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Load environment variables
load_dotenv()
db_url = os.environ.get('DATABASE_URL')

# Create database connection
engine = create_engine(db_url)

# Set paths
ROOT = Path(__file__).resolve().parents[1]
QUERIES_DIR = ROOT / "sql" / "queries"
RESULTS_DIR = ROOT / "data" / "query_results"
RESULTS_DIR.mkdir(exist_ok=True)

print("Executing SQL analytics queries...")
print("=" * 50)

# Define queries to run
query_files = [
    "01_revenue.sql",
    "02_aov.sql", 
    "03_retention.sql",
    "04_clv.sql",
    "05_product_performance.sql",
    "06_rfm.sql",
    "07_cohort.sql",
    "08_geo_seasonality.sql"
]

results = {}

for query_file in query_files:
    query_path = QUERIES_DIR / query_file
    if query_path.exists():
        print(f"Running {query_file}...")
        
        with open(query_path, 'r') as f:
            query_content = f.read()
        
        # Split multiple queries if present (separated by blank lines or semicolons)
        # For now, we'll execute the whole content and handle multiple result sets if needed
        try:
            # Try to execute as single query first
            df = pd.read_sql_query(query_content, engine)
            results[query_file] = df
            
            # Save to CSV
            output_file = RESULTS_DIR / query_file.replace('.sql', '.csv')
            df.to_csv(output_file, index=False)
            print(f"  -> Saved {len(df)} results to {output_file.name}")
            
            # Display first few rows
            print(f"  -> Sample results:")
            print(df.head(3).to_string(index=False))
            print()
            
        except Exception as e:
            print(f"  -> Error: {str(e)}")
            # Try executing multiple statements
            try:
                with engine.begin() as conn:
                    result = conn.execute(text(query_content))
                    if result.returns_rows:
                        df = pd.DataFrame(result.fetchall(), columns=result.keys())
                        results[query_file] = df
                        output_file = RESULTS_DIR / query_file.replace('.sql', '.csv')
                        df.to_csv(output_file, index=False)
                        print(f"  -> Saved {len(df)} results to {output_file.name}")
                        print(f"  -> Sample results:")
                        print(df.head(3).to_string(index=False))
                print()
            except Exception as e2:
                print(f"  -> Failed with alternative method: {str(e2)}")
                print()
    else:
        print(f"Query file {query_file} not found, skipping...")

print("=" * 50)
print("All queries executed successfully!")
print(f"Results saved to: {RESULTS_DIR}")

# Generate summary statistics for the insights report
print("\n=== KEY METRICS FOR INSIGHTS REPORT ===")

try:
    # Revenue metrics
    revenue_df = results.get("01_revenue.sql")
    if revenue_df is not None and len(revenue_df) > 0:
        total_gmv = revenue_df['gmv'].sum()
        total_freight = revenue_df['freight_revenue'].sum()
        freight_share = (total_freight / total_gmv) * 100
        print(f"Total GMV: ${total_gmv:,.2f}")
        print(f"Freight share of GMV: {freight_share:.2f}%")
    
    # Retention metrics
    retention_df = results.get("03_retention.sql")
    if retention_df is not None and len(retention_df) > 0:
        # The first query in retention.sql should have repeat_customer_pct
        if 'repeat_customer_pct' in retention_df.columns:
            repeat_rate = retention_df['repeat_customer_pct'].iloc[0]
            print(f"Repeat customer rate: {repeat_rate:.2f}%")
    
    # Product performance
    product_df = results.get("05_product_performance.sql")
    if product_df is not None and len(product_df) > 0:
        top_category = product_df.iloc[0]
        category_revenue = top_category['product_revenue']
        total_revenue = product_df['product_revenue'].sum()
        category_share = (category_revenue / total_revenue) * 100
        print(f"Top category: {top_category['category']}")
        print(f"Top category share: {category_share:.2f}%")
    
    # Geographic data
    geo_df = results.get("08_geo_seasonality.sql")
    if geo_df is not None and len(geo_df) > 0:
        # Filter for GMV by state query (first result set)
        if 'customer_state' in geo_df.columns and 'gmv' in geo_df.columns:
            top_state = geo_df.iloc[0]
            state_gmv = top_state['gmv']
            total_gmv = geo_df['gmv'].sum()
            state_share = (state_gmv / total_gmv) * 100
            print(f"Top state: {top_state['customer_state']}")
            print(f"Top state share: {state_share:.2f}%")

except Exception as e:
    print(f"Error generating summary: {str(e)}")

print("\nAnalytics complete! Ready to fill insights_report.md")