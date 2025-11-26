import pandas as pd
import sqlite3
import os

# Define constants for data directory and database name
DATA_DIR = 'data'
# Define the SQLite database name
DB_NAME = 'olist_ecommerce.db'

# Mapping CSV filenames to clean SQL Table names
# Key = CSV filename, Value = SQL Table name
FILES_TO_LOAD = {
    'olist_customers_dataset.csv': 'customers',
    'olist_orders_dataset.csv': 'orders',
    'olist_order_items_dataset.csv': 'order_items',
    'olist_order_payments_dataset.csv': 'payments',
    'olist_products_dataset.csv': 'products'
}

def create_database():  
    """
    Reads specific CSV files and converts them into a SQLite database.
    """
    if not os.path.exists(DATA_DIR):  # Check if data directory exists
        print(f"❌ Error: Directory '{DATA_DIR}' not found. Please create it and add your CSVs.")
        return
    
    # Connect to SQLite database (it will be created if it doesn't exist)
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()  # Create a cursor object
    print(f"🔌 Connected to database: {DB_NAME}")

    for csv_file, table_name in FILES_TO_LOAD.items():  # Iterate over each file and corresponding table name
        file_path = os.path.join(DATA_DIR, csv_file)  # Full path to the CSV file
        
        if os.path.exists(file_path):  # Check if the CSV file exists
            print(f"   Processing {csv_file} -> Table: '{table_name}'...")
            try:
                # Read CSV using Pandas
                df = pd.read_csv(file_path)
                
                # Write to SQL
                # if_exists='replace' means it will overwrite the table if you run this script twice
                df.to_sql(table_name, conn, if_exists='replace', index=False)
                
                print(f"   ✅ Loaded {len(df)} rows into '{table_name}'.")
                
            except Exception as e:  # Catch any exception during file reading or SQL writing
                print(f"   ❌ Error loading {csv_file}: {e}")
        else: # File does not exist
            print(f"   ⚠️  Warning: File {csv_file} not found in '{DATA_DIR}'. Skipping.")

     # Verification Step: List all tables created
    print("\n--- 🔍 Verification: Tables in Database ---")
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table';") # Query to get all table names
    tables = cursor.fetchall() # Fetch all results
    for table in tables: # Iterate and print each table name
        print(f"📄 {table[0]}")  # Print table name

    conn.close()  # Close the database connection
    print(f"\n🎉 Success! Database '{DB_NAME}' is ready.")

if __name__ == "__main__":
    create_database()  # Run the database creation function