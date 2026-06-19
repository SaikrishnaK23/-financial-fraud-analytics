import pandas as pd
import numpy as np
from faker import Faker

fake = Faker()

records = []

for i in range(10000):

    merchant = np.random.choice([
        "Amazon",
        "amazon",
        "AMAZON",
        "Amazon India",
        "Flipkart",
        "FLIPKART",
        "Paytm",
        "PAYTM",
        "Reliance"
    ])

    location = np.random.choice([
        "Hyderabad",
        "Mumbai",
        "Delhi",
        "Chennai",
        "Bangalore"
    ])

    amount = round(
        np.random.uniform(100,100000),
        2
    )

    records.append({

        "TransactionID": i+1,

        "CustomerID": np.random.randint(
            1000,
            9999
        ),

        "Merchant": merchant,

        "Location": location,

        "TransactionType": np.random.choice([
            "UPI",
            "Credit Card",
            "Debit Card",
            "Net Banking"
        ]),

        "Amount": amount,

        "TransactionDate":
            fake.date_between(
                start_date="-1y",
                end_date="today"
            ),

        "FraudFlag":
            np.random.choice(
                [0,1],
                p=[0.95,0.05]
            )
    })

df = pd.DataFrame(records)

# ------------------------
# Introduce Missing Values
# ------------------------

missing_rows = np.random.choice(
    df.index,
    200,
    replace=False
)

df.loc[
    missing_rows,
    "Location"
] = None

# ------------------------
# Negative Amounts
# ------------------------

bad_amount_rows = np.random.choice(
    df.index,
    50,
    replace=False
)

df.loc[
    bad_amount_rows,
    "Amount"
] = -500

# ------------------------
# Duplicate Records
# ------------------------

duplicates = df.sample(
    150,
    random_state=42
)

df = pd.concat(
    [df, duplicates],
    ignore_index=True
)

df.to_csv(
    "../dataset/raw_transactions.csv",
    index=False
)

print("Raw Dataset Created")