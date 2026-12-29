-- Query 06: Window Functions
-- A. Top 3 distinct fraud amount ranks per simulated day.
-- DENSE_RANK may return more than 3 rows per day when amounts tie.
WITH ranked_transactions AS (
    SELECT step, type, amount,
           ((step - 1) / 24) + 1 AS simulated_day,
           DENSE_RANK() OVER (
               PARTITION BY ((step - 1) / 24) + 1 ORDER BY amount DESC
           ) AS transaction_rank
    FROM transactions
    WHERE isFraud = 1
)
SELECT *
FROM ranked_transactions
WHERE transaction_rank <= 3
ORDER BY simulated_day, transaction_rank;

-- B. Exactly one highest-value fraud transaction per simulated day.
-- Tie-breakers are not a unique transaction identifier.
WITH ranked_transactions AS (
    SELECT step, type, amount,
           ((step - 1) / 24) + 1 AS simulated_day,
           ROW_NUMBER() OVER (
               PARTITION BY ((step - 1) / 24) + 1
               ORDER BY amount DESC, step ASC, type ASC
           ) AS row_num
    FROM transactions
    WHERE isFraud = 1
)
SELECT simulated_day, step, type, amount
FROM ranked_transactions
WHERE row_num = 1
ORDER BY simulated_day;

-- C. Previous fraud amount and difference for simulated Day 1.
SELECT step, type, amount,
       LAG(amount) OVER (ORDER BY step, type) AS previous_amount,
       amount - LAG(amount) OVER (ORDER BY step, type) AS amount_difference
FROM transactions
WHERE isFraud = 1
  AND ((step - 1) / 24) + 1 = 1
ORDER BY step, type;

-- D. Running total of fraud amounts for simulated Day 1.
SELECT step, type, amount,
       SUM(amount) OVER (
           ORDER BY step, type
           ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
       ) AS running_total
FROM transactions
WHERE isFraud = 1
  AND ((step - 1) / 24) + 1 = 1
ORDER BY step, type
LIMIT 10;
