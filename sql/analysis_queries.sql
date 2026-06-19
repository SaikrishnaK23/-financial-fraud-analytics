SELECT ROUND(SUM(FraudFlag)*100.0/COUNT(*),2) AS FraudPercentage
FROM transactions;

SELECT Location, COUNT(*) AS FraudCount
FROM transactions
WHERE FraudFlag = 1
GROUP BY Location
ORDER BY FraudCount DESC;

SELECT Merchant, COUNT(*) AS FraudTransactions
FROM transactions
WHERE FraudFlag = 1
GROUP BY Merchant
ORDER BY FraudTransactions DESC;
