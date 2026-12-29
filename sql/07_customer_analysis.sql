-- Query 07: Customer / Origin Account Analysis
-- nameOrig is the originating account identifier in this synthetic dataset.

-- A. Top 10 origin accounts by total transaction amount.
SELECT nameOrig AS customer_id, COUNT(*) AS total_transactions,
       SUM(amount) AS total_amount, ROUND(AVG(amount), 2) AS average_amount,
       MAX(amount) AS maximum_amount, SUM(isFraud) AS fraud_transactions
FROM transactions
GROUP BY nameOrig
ORDER BY total_amount DESC
LIMIT 10;

-- B. Repeat origin accounts.
SELECT nameOrig AS customer_id, COUNT(*) AS total_transactions,
       SUM(amount) AS total_amount, ROUND(AVG(amount), 2) AS average_amount,
       SUM(isFraud) AS fraud_transactions
FROM transactions
GROUP BY nameOrig
HAVING COUNT(*) > 1
ORDER BY total_transactions DESC
LIMIT 10;

-- C. Repeat origin accounts with at least one fraud-labelled transaction.
SELECT nameOrig AS customer_id, COUNT(*) AS total_transactions,
       SUM(amount) AS total_amount, SUM(isFraud) AS fraud_transactions
FROM transactions
GROUP BY nameOrig
HAVING COUNT(*) > 1 AND SUM(isFraud) > 0
ORDER BY fraud_transactions DESC, total_transactions DESC
LIMIT 10;

-- D. All transactions belonging to origin accounts with fraud-labelled records.
SELECT COUNT(*) AS total_fraud_origin_transactions,
       COUNT(DISTINCT t.nameOrig) AS fraud_origin_customers,
       ROUND(AVG(customer_txn.total_txns), 2)
           AS avg_total_transactions_per_customer
FROM transactions t
JOIN (
    SELECT DISTINCT nameOrig
    FROM transactions
    WHERE isFraud = 1
) f ON t.nameOrig = f.nameOrig
JOIN (
    SELECT nameOrig, COUNT(*) AS total_txns
    FROM transactions
    GROUP BY nameOrig
) customer_txn ON t.nameOrig = customer_txn.nameOrig;
