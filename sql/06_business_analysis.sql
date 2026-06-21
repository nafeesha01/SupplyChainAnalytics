SELECT
    o.order_region,
    ROUND(SUM(oi.sales),2) AS revenue,
    COUNT(DISTINCT o.order_id) AS orders,
    ROUND(AVG(oi.sales),2) AS average_order_value
FROM orders o
JOIN order_items oi
ON o.order_id = oi.order_id
GROUP BY o.order_region
ORDER BY revenue DESC;

SELECT
    p.category_name,
    ROUND(SUM(oi.sales),2) AS revenue,
    ROUND(SUM(oi.profit),2) AS profit,
    ROUND(AVG(oi.profit_ratio)*100,2) AS average_margin
FROM order_items oi
JOIN products p
ON oi.product_id = p.product_id
GROUP BY p.category_name
ORDER BY revenue DESC;

SELECT
    c.customer_segment,
    COUNT(DISTINCT o.order_id) AS orders,
    ROUND(SUM(oi.sales),2) AS revenue,
    ROUND(AVG(oi.sales),2) AS average_sales
FROM customers c
JOIN orders o
ON c.customer_id = o.customer_id
JOIN order_items oi
ON o.order_id = oi.order_id
GROUP BY c.customer_segment
ORDER BY revenue DESC;