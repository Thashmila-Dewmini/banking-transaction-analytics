SELECT * 
FROM transactions
LIMIT 10;

SELECT
    COUNT(*) AS total_transactions,
    COUNT(DISTINCT customer_id) AS unique_customers,
    SUM(amount) AS total_transaction_value,
    AVG(amount) AS average_transaction_value,
    MIN(amount) AS minimum_transaction,
    MAX(amount) AS maximum_transaction
FROM transactions;

SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_amount,
    ROUND(AVG(amount), 2) AS average_amount
FROM transactions
GROUP BY transaction_type
ORDER BY transaction_count DESC;

SELECT
    location,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_transaction_value
FROM transactions
GROUP BY location
ORDER BY total_transaction_value DESC;

SELECT
    transaction_id,
    customer_id,
    transaction_date,
    transaction_type,
    amount,
    location
FROM transactions
WHERE amount > 100000
ORDER BY amount DESC;

SELECT
    customer_id,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_transaction_value,
    ROUND(AVG(amount), 2) AS average_transaction_value
FROM transactions
GROUP BY customer_id
ORDER BY total_transaction_value DESC
LIMIT 10;

SELECT
    c.customer_id,
    c.customer_segment,
    c.account_type,
    COUNT(t.transaction_id) AS transaction_count,
    ROUND(SUM(t.amount), 2) AS total_transaction_value
FROM customers AS c
INNER JOIN transactions AS t
    ON c.customer_id = t.customer_id
GROUP BY
    c.customer_id,
    c.customer_segment,
    c.account_type
ORDER BY total_transaction_value DESC
LIMIT 15;

SELECT
    transaction_id,
    customer_id,
    amount,
    CASE
        WHEN amount >= 100000 THEN 'High Value'
        WHEN amount >= 25000 THEN 'Medium Value'
        ELSE 'Low Value'
    END AS transaction_category
FROM transactions
ORDER BY amount DESC
LIMIT 20;

SELECT
    flag_reason,
    COUNT(*) AS flagged_count,
    ROUND(AVG(amount), 2) AS average_amount,
    ROUND(SUM(amount), 2) AS total_amount
FROM transactions
WHERE is_flagged = 1
GROUP BY flag_reason
ORDER BY flagged_count DESC;

SELECT
    strftime('%Y-%m', transaction_date) AS transaction_month,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_transaction_value
FROM transactions
GROUP BY transaction_month
ORDER BY transaction_month;

SELECT
    customer_id,
    COUNT(*) AS transaction_count
FROM transactions
GROUP BY customer_id
HAVING COUNT(*) > 20
ORDER BY transaction_count DESC;

SELECT
    transaction_type,
    COUNT(*) AS transaction_count,
    ROUND(AVG(amount), 2) AS average_amount
FROM transactions
GROUP BY transaction_type
HAVING AVG(amount) > 4400
ORDER BY average_amount DESC;

SELECT
    customer_id,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_amount
FROM transactions
WHERE transaction_status = 'Completed'
GROUP BY customer_id
HAVING SUM(amount) > 100000
ORDER BY total_amount DESC;