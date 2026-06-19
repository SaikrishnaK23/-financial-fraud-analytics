import pandas as pd
import mysql.connector

# Read cleaned file

df = pd.read_csv(
    "../dataset/cleaned_transactions.csv"
)

# Connect MySQL

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="fraud_analytics"
)

cursor = conn.cursor()

# Insert rows

for _, row in df.iterrows():

    sql = """
    INSERT INTO transactions
    (
        TransactionID,
        CustomerID,
        Merchant,
        Location,
        TransactionType,
        Amount,
        TransactionDate,
        FraudFlag
    )
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
    """

    values = (
        int(row["TransactionID"]),
        int(row["CustomerID"]),
        row["Merchant"],
        row["Location"],
        row["TransactionType"],
        float(row["Amount"]),
        row["TransactionDate"],
        int(row["FraudFlag"])
    )

    cursor.execute(sql, values)

conn.commit()

print(
    cursor.rowcount,
    "records inserted"
)

cursor.close()
conn.close()