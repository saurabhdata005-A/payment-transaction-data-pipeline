-- Query 03: Overall Fraud Metrics
SELECT COUNT(*) AS total_fraud_transactions,
       SUM(amount) AS total_fraud_amount,
       ROUND(AVG(amount), 2) AS average_fraud_amount,
       MAX(amount) AS maximum_fraud_amount,
       MIN(amount) AS minimum_fraud_amount
FROM transactions
WHERE isFraud = 1;
