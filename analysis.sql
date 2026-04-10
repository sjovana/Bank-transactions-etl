-- Total spending per user
SELECT 
    user_id,
    ROUND(SUM(amount), 2) AS total_spent
FROM transactions
WHERE amount < 0
GROUP BY user_id
ORDER BY total_spent;


-- Spending by category
SELECT 
    category,
    ROUND(SUM(amount), 2) AS total_spent
FROM transactions
WHERE amount < 0
GROUP BY category
ORDER BY total_spent;


-- Monthly transaction volume
SELECT 
    strftime('%Y-%m', transaction_date) AS month,
    ROUND(SUM(amount), 2) AS total_amount
FROM transactions
GROUP BY month
ORDER BY month;


-- Income vs expense comparison
SELECT 
    CASE 
        WHEN amount > 0 THEN 'income'
        ELSE 'expense'
    END AS transaction_type,
    ROUND(SUM(amount), 2) AS total
FROM transactions
GROUP BY transaction_type;


