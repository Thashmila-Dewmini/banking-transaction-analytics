
import sqlite3
import pandas as pd
import numpy as np

from pathlib import Path

# --------------------------------------------------
# 1. Define project paths
# --------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = (
    PROJECT_ROOT
    / "data"
    / "raw"
    / "banking_transactions.csv"
)

DATABASE_DIR = PROJECT_ROOT / "database"
DATABASE_DIR.mkdir(parents=True, exist_ok=True)

DATABASE_PATH = DATABASE_DIR / "banking_analytics.db"


# --------------------------------------------------
# 2. Load the transaction dataset
# --------------------------------------------------

df = pd.read_csv(DATA_PATH)

df["transaction_date"] = pd.to_datetime(
    df["transaction_date"]
)

# SQLite stores Boolean values as integers:
# False = 0, True = 1

df["is_flagged"] = (
    df["is_flagged"].astype(int)
)


# --------------------------------------------------
# 3. Create a customers table
# --------------------------------------------------

# The original dataset contains customer IDs but
# no customer profile attributes.
# We generate synthetic attributes for this project.

rng = np.random.default_rng(42)

customer_ids = sorted(df["customer_id"].unique())

customers = pd.DataFrame({
    "customer_id": customer_ids,

    "customer_segment": rng.choice(
        ["Standard", "Premium", "Business"],
        size=len(customer_ids),
        p=[0.65, 0.25, 0.10]
    ),

    "account_type": rng.choice(
        ["Savings", "Current"],
        size=len(customer_ids),
        p=[0.75, 0.25]
    )
})


# --------------------------------------------------
# 4. Create the database and tables
# --------------------------------------------------

connection = sqlite3.connect(DATABASE_PATH)

# Enable foreign key enforcement
connection.execute("PRAGMA foreign_keys = ON")

cursor = connection.cursor()

cursor.execute("DROP TABLE IF EXISTS transactions")
cursor.execute("DROP TABLE IF EXISTS customers")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS customers (
        customer_id TEXT PRIMARY KEY,
        customer_segment TEXT NOT NULL,
        account_type TEXT NOT NULL
    )
""")

cursor.execute("""
    CREATE TABLE IF NOT EXISTS transactions (
        transaction_id TEXT PRIMARY KEY,
        customer_id TEXT NOT NULL,
        transaction_date TEXT NOT NULL,
        transaction_type TEXT,
        merchant_category TEXT,
        amount REAL NOT NULL,
        payment_method TEXT,
        location TEXT,
        account_balance REAL,
        transaction_status TEXT,
        is_flagged INTEGER,
        flag_reason TEXT,

        FOREIGN KEY (customer_id)
        REFERENCES customers(customer_id)
    )
""")

connection.commit()


# --------------------------------------------------
# 5. Insert customer records
# --------------------------------------------------

customers.to_sql(
    "customers",
    connection,
    if_exists="append",
    index=False
)


# --------------------------------------------------
# 6. Insert transaction records
# --------------------------------------------------

df["transaction_date"] = (
    df["transaction_date"].dt.strftime(
        "%Y-%m-%d %H:%M:%S"
    )
)

df.to_sql(
    "transactions",
    connection,
    if_exists="append",
    index=False
)


# --------------------------------------------------
# 7. Verify database creation
# --------------------------------------------------

customer_count = pd.read_sql_query(
    "SELECT COUNT(*) AS total_customers FROM customers",
    connection
)

transaction_count = pd.read_sql_query(
    "SELECT COUNT(*) AS total_transactions FROM transactions",
    connection
)

print("\nDATABASE CREATED SUCCESSFULLY")
print("--------------------------------")

print("Database:", DATABASE_PATH)

print("\nCustomer records:")
print(customer_count)

print("\nTransaction records:")
print(transaction_count)

connection.close()
