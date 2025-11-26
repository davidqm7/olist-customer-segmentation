import pandas as pd
import sqlite3
import os

# --- CONFIGURATION ---
DB_PATH = 'olist_ecommerce.db'  # Path to database
OUTPUT_FILE = 'data/rfm_data.csv'  # Output CSV file path

def extract_data():
    """
    Connects to the database, runs a SQL join query, and exports the data to CSV.
    """
     # Connect to the database
    conn = sqlite3.connect(DB_PATH)

      # --- THE SQL QUERY ---
    # We need 3 key things for RFM:
    # 1. Who? (customer_unique_id) -> Found in 'customers' table
    # 2. When? (order_purchase_timestamp) -> Found in 'orders' table
    # 3. How much? (payment_value) -> Found in 'payments' table

    query = """
     SELECT 
        c.customer_unique_id,
        o.order_id,
        o.order_purchase_timestamp,
        p.payment_value,
        o.order_status
    FROM orders o
    -- Join to get the real User ID
    JOIN customers c ON o.customer_id = c.customer_id
    -- Join to get the money spent
    JOIN payments p ON o.order_id = p.order_id
    WHERE 
        -- Filter out bad data (cancelled orders usually don't count for revenue)
        o.order_status != 'canceled' 
        AND o.order_status != 'unavailable';
    """

    print(" Executing SQL Query...")

    try:
        df = pd.read_sql_query(query, conn)
        # Quick sanity check
        print(f"   Rows retrieved: {len(df)}")
        print("   Sample data:")
        print(df.head(3))

        # Save to CSV
        df.to_csv(OUTPUT_FILE, index=False)
        print(f"✅ Data successfully exported to {OUTPUT_FILE}")

    except Exception as e:
        print(f"Error executing query: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    extract_data()