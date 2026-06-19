import pandas as pd

df = pd.read_csv(
    "../dataset/raw_transactions.csv"
)

initial_count = len(df)

duplicate_count = df.duplicated().sum()

missing_locations = (
    df["Location"]
    .isnull()
    .sum()
)

invalid_amounts = len(
    df[df["Amount"] <= 0]
)

# ------------------------
# Remove Duplicates
# ------------------------

df.drop_duplicates(
    inplace=True
)

# ------------------------
# Fix Missing Locations
# ------------------------

df["Location"] = (
    df["Location"]
    .fillna("Unknown")
)

# ------------------------
# Remove Invalid Amounts
# ------------------------

df = df[
    df["Amount"] > 0
]

# ------------------------
# Standardize Merchants
# ------------------------

merchant_mapping = {

    "amazon":"Amazon",
    "AMAZON":"Amazon",
    "Amazon India":"Amazon",

    "FLIPKART":"Flipkart",

    "PAYTM":"Paytm"
}

df["Merchant"] = (
    df["Merchant"]
    .replace(merchant_mapping)
)

final_count = len(df)

# ------------------------
# Quality Report
# ------------------------

report = pd.DataFrame({

    "Metric":[

        "Original Records",

        "Duplicates Removed",

        "Missing Values Fixed",

        "Invalid Amounts Removed",

        "Final Records"

    ],

    "Count":[

        initial_count,

        duplicate_count,

        missing_locations,

        invalid_amounts,

        final_count
    ]
})

report.to_csv(
    "../dataset/data_quality_report.csv",
    index=False
)

df.to_csv(
    "../dataset/cleaned_transactions.csv",
    index=False
)

print(report)