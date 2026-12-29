-- Query 05: Daily Fraud Analysis by Transaction Type
SELECT ((step - 1) / 24) + 1 AS simulated_day,
       type,
       COUNT(*) AS total_transactions,
       SUM(isFraud) AS fraud_transactions,
       ROUND(SUM(isFraud)::NUMERIC / COUNT(*) * 100, 3) AS fraud_percentage,
       SUM(CASE WHEN isFraud = 1 THEN amount ELSE 0 END) AS fraud_amount
FROM transactions
WHERE type IN ('CASH_OUT', 'TRANSFER')
GROUP BY simulated_day, type
ORDER BY simulated_day, type;
