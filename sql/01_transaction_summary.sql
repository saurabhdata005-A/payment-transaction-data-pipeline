-- Query 01: Transaction Summary by Type
SELECT type, COUNT(*) AS total_transactions, SUM(amount) AS total_amount,
       ROUND(AVG(amount), 2) AS average_amount
FROM transactions
GROUP BY type
ORDER BY total_transactions DESC;
