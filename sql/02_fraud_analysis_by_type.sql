-- Query 02: Fraud Analysis by Transaction Type
SELECT type, COUNT(*) AS total_transactions, SUM(isFraud) AS fraud_transactions,
       ROUND(SUM(isFraud)::NUMERIC / COUNT(*) * 100, 3) AS fraud_percentage
FROM transactions
GROUP BY type
ORDER BY fraud_percentage DESC;
