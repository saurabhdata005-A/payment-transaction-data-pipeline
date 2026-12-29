-- Query 04: Daily Fraud Analysis
-- PaySim simulation: 24 steps = 1 simulated day, not a calendar date.
SELECT ((step - 1) / 24) + 1 AS simulated_day,
       COUNT(*) AS total_transactions,
       SUM(isFraud) AS fraud_transactions,
       ROUND(SUM(isFraud)::NUMERIC / COUNT(*) * 100, 3) AS fraud_percentage
FROM transactions
GROUP BY simulated_day
ORDER BY simulated_day;
