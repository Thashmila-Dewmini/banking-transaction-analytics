
import numpy as np
import pandas as pd
from pathlib import Path


# 1. Configuration

RANDOM_SEED = 42
NUMBER_OF_TRANSACTIONS = 20_000
NUMBER_OF_CUSTOMERS = 1_000

rng = np.random.default_rng(RANDOM_SEED)

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parent.parent

RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)



# 2. Define banking transaction categories

transaction_types = [
    "Transfer",
    "Withdrawal",
    "Deposit",
    "Payment"
]

merchant_categories = [
    "Groceries",
    "Shopping",
    "Restaurants",
    "Fuel",
    "Utilities",
    "Healthcare",
    "Travel",
    "Entertainment"
]

payment_methods = [
    "Debit Card",
    "Credit Card",
    "Bank Transfer",
    "Mobile Banking"
]

locations = [
    "Colombo",
    "Galle",
    "Kandy",
    "Negombo",
    "Matara",
    "Jaffna",
    "Kurunegala",
    "Anuradhapura"
]

statuses = [
    "Completed",
    "Pending",
    "Failed"
]



# 3. Generate customer IDs and transaction IDs

customer_ids = [
    f"CUST{i:04d}"
    for i in range(1, NUMBER_OF_CUSTOMERS + 1)
]

transaction_ids = [
    f"TXN{i:06d}"
    for i in range(1, NUMBER_OF_TRANSACTIONS + 1)
]



# 4. Generate transaction dates

start_date = pd.Timestamp("2026-01-01")
end_date = pd.Timestamp("2026-11-30")

random_days = rng.integers(
    0,
    (end_date - start_date).days + 1,
    NUMBER_OF_TRANSACTIONS
)

random_hours = rng.integers(0, 24, NUMBER_OF_TRANSACTIONS)
random_minutes = rng.integers(0, 60, NUMBER_OF_TRANSACTIONS)

transaction_dates = (
    start_date
    + pd.to_timedelta(random_days, unit="D")
    + pd.to_timedelta(random_hours, unit="h")
    + pd.to_timedelta(random_minutes, unit="m")
)



# 5. Generate transaction amounts

# Lognormal distribution creates mostly smaller
# transactions and a smaller number of larger ones.

amounts = rng.lognormal(
    mean=8.0,
    sigma=0.8,
    size=NUMBER_OF_TRANSACTIONS
)

amounts = np.round(amounts, 2)



# 6. Create the transaction DataFrame

df = pd.DataFrame({
    "transaction_id": transaction_ids,

    "customer_id": rng.choice(
        customer_ids,
        NUMBER_OF_TRANSACTIONS
    ),

    "transaction_date": transaction_dates,

    "transaction_type": rng.choice(
        transaction_types,
        NUMBER_OF_TRANSACTIONS
    ),

    "merchant_category": rng.choice(
        merchant_categories,
        NUMBER_OF_TRANSACTIONS
    ),

    "amount": amounts,

    "payment_method": rng.choice(
        payment_methods,
        NUMBER_OF_TRANSACTIONS
    ),

    "location": rng.choice(
        locations,
        NUMBER_OF_TRANSACTIONS
    ),

    "account_balance": np.round(
        rng.uniform(5_000, 1_000_000, NUMBER_OF_TRANSACTIONS),
        2
    ),

    "transaction_status": rng.choice(
        statuses,
        NUMBER_OF_TRANSACTIONS,
        p=[0.94, 0.04, 0.02]
    )
})



# 7. Introduce synthetic unusual transactions

df["is_flagged"] = False
df["flag_reason"] = "Normal"

# Pattern 1: Unusually large transactions
large_indices = rng.choice(
    df.index,
    size=200,
    replace=False
)

df.loc[large_indices, "amount"] *= 10

df.loc[large_indices, "is_flagged"] = True
df.loc[large_indices, "flag_reason"] = "Unusually large amount"


# Pattern 2: Multiple transactions by the same
# customer within a short period
repeat_customers = rng.choice(
    customer_ids,
    size=50,
    replace=False
)

for customer in repeat_customers:

    customer_indices = df.index[
        df["customer_id"] == customer
    ]

    if len(customer_indices) >= 3:

        selected_indices = rng.choice(
            customer_indices,
            size=3,
            replace=False
        )

        base_time = df.loc[
            selected_indices[0],
            "transaction_date"
        ]

        base_amount = df.loc[
            selected_indices[0],
            "amount"
        ]

        for index in selected_indices:

            df.loc[index, "transaction_date"] = (
                base_time
                + pd.Timedelta(minutes=int(rng.integers(1, 6)))
            )

            df.loc[index, "amount"] = base_amount

            df.loc[index, "is_flagged"] = True
            df.loc[index, "flag_reason"] = (
                "Repeated transaction pattern"
            )



# 8. Sort transactions by date

df = df.sort_values(
    by="transaction_date"
).reset_index(drop=True)



# 9. Save the dataset

output_path = RAW_DATA_DIR / "banking_transactions.csv"

df.to_csv(output_path, index=False)



# 10. Display dataset information

print("\nBANKING TRANSACTION DATASET GENERATED")
print("--------------------------------------")

print(f"Total transactions: {len(df):,}")

print(
    f"Unique customers: {df['customer_id'].nunique():,}"
)

print(
    f"Flagged transactions: {df['is_flagged'].sum():,}"
)

print(
    f"Total transaction value: "
    f"LKR {df['amount'].sum():,.2f}"
)

print(f"\nSaved dataset to: {output_path}")

print("\nFirst five records:")
print(df.head())

print("\nDataset information:")
print(df.info())

print("\nFlag distribution:")
print(df["is_flagged"].value_counts())
