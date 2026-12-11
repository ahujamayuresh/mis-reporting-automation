-- Running revenue and day-over-day growth with window functions
WITH daily AS (
    SELECT order_date, SUM(revenue) AS revenue FROM sales GROUP BY order_date
)
SELECT order_date, revenue,
       SUM(revenue) OVER (ORDER BY order_date) AS running_revenue,
       LAG(revenue) OVER (ORDER BY order_date) AS prev_day_revenue,
       ROUND((revenue - LAG(revenue) OVER (ORDER BY order_date)) * 100.0
             / NULLIF(LAG(revenue) OVER (ORDER BY order_date), 0), 1) AS growth_pct
FROM daily ORDER BY order_date;
