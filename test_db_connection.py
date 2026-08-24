"""Test PostgreSQL connection with different passwords"""
import psycopg2

passwords_to_try = ['Anudeep1914', 'Anudeep1225']

for password in passwords_to_try:
    try:
        conn = psycopg2.connect(
            host="localhost",
            port=5432,
            database="postgres",  # Connect to default database first
            user="postgres",
            password=password
        )
        print(f"SUCCESS: Password '{password}' works!")
        conn.close()
        break
    except psycopg2.OperationalError as e:
        print(f"FAILED: Password '{password}' failed: {str(e)[:50]}...")
else:
    print("None of the passwords worked. Please check your PostgreSQL credentials.")