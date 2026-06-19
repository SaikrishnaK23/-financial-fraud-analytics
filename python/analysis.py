import pandas as pd

df = pd.read_csv("../dataset/cleaned_transactions.csv")

total_transactions = len(df)
fraud_transactions = len(df[df["FraudFlag"] == 1])

print("Total Transactions:", total_transactions)
print("Fraud Transactions:", fraud_transactions)
print("Fraud Percentage:", round(fraud_transactions*100/total_transactions,2))
