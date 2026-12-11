-- Daily MIS summary (sample schema, no company data)
SELECT order_date,
       COUNT(DISTINCT order_id) AS orders,
       SUM(units) AS units,
       SUM(revenue) AS revenue,
       ROUND(SUM(revenue) * 1.0 / NULLIF(COUNT(DISTINCT order_id), 0), 2) AS aov
FROM sales
GROUP BY order_date
ORDER BY order_date DESC;
