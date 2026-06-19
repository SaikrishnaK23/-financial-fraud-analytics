CREATE DATABASE fraud_analytics;

USE fraud_analytics;

CREATE TABLE transactions (
TransactionID INT PRIMARY KEY,
CustomerID INT,
Merchant VARCHAR(100),
Location VARCHAR(100),
TransactionType VARCHAR(50),
Amount DECIMAL(12,2),
TransactionDate DATE,
FraudFlag INT
);
