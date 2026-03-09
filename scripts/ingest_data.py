import pandas as pd
import sqlite3
import os

def ingest_data():
    # Paths are relative to the root of your project
    csv_path = 'data/loan.csv'
    db_path = 'data/loan_database.db'
    
    # 1. Check if the CSV exists in the data folder
    if not os.path.exists(csv_path):
        print(f"❌ Error: Could not find {csv_path}")
        print("Please ensure loan.csv is inside the 'data' folder.")
        return

    # 2. Load the CSV
    df = pd.read_csv(csv_path)
    print(f"📊 Loaded {len(df)} rows from {csv_path}")

    # 3. Connect to SQLite and save
    # This creates 'loan_database.db' inside the 'data' folder
    conn = sqlite3.connect(db_path)
    df.to_sql('loans', conn, if_exists='replace', index=False)
    conn.close()

    print(f"✅ Success! Database created at: {db_path}")

if __name__ == "__main__":
    ingest_data() 