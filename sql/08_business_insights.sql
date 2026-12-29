-- Query 08: Final Business Insights / KPI Queries
-- Amounts are PaySim dataset units; do not assume INR.

-- A. Overall KPIs.
SELECT COUNT(*) AS total_transactions,
       SUM(amount) AS total_transaction_amount,
       ROUND(AVG(amount), 2) AS average_transaction_amount,
       SUM(isFraud) AS fraud_transactions,
       SUM(CASE WHEN isFraud = 1 THEN amount ELSE 0 END) AS fraud_amount,
       ROUND(SUM(isFraud)::NUMERIC / COUNT(*) * 100, 3) AS fraud_percentage
FROM transactions;

-- B. Transaction type performance and fraud metrics.
SELECT type, COUNT(*) AS total_transactions,
       SUM(amount) AS total_amount, ROUND(AVG(amount), 2) AS average_amount,
       SUM(isFraud) AS fraud_transactions,
       ROUND(SUM(isFraud)::NUMERIC / COUNT(*) * 100, 3)
           AS fraud_transaction_percentage,
       SUM(CASE WHEN isFraud = 1 THEN amount ELSE 0 END) AS fraud_amount,
       ROUND(
           SUM(CASE WHEN isFraud = 1 THEN amount ELSE 0 END)
           / NULLIF(SUM(amount), 0) * 100, 3
       ) AS fraud_amount_percentage
FROM transactions
GROUP BY type
ORDER BY total_transactions DESC;

-- C. Simulated 30-day buckets. Final bucket may be partial.
SELECT (((step - 1) / 24) / 30) + 1 AS simulated_month,
       COUNT(*) AS total_transactions,
       ROUND(SUM(amount), 2) AS total_amount,
       SUM(isFraud) AS fraud_transactions,
       ROUND(SUM(isFraud)::NUMERIC / COUNT(*) * 100, 3) AS fraud_percentage
FROM transactions
GROUP BY simulated_month
ORDER BY simulated_month;

-- D. Portfolio KPI snapshot.
SELECT COUNT(*) AS total_transactions,
       COUNT(DISTINCT nameOrig) AS unique_origin_accounts,
       COUNT(DISTINCT type) AS transaction_types,
       SUM(isFraud) AS fraud_transactions,
       ROUND(SUM(isFraud)::NUMERIC / COUNT(*) * 100, 3) AS fraud_percentage,
       ROUND(AVG(amount), 2) AS average_transaction_amount,
       MAX(amount) AS highest_transaction_amount
FROM transactions;
