-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: What is data grain? Why you must know what one row in a table means (https://analyticsmadesimple.com/tutorials/what-is-grain-in-data/)
-- License: MIT

SELECT
  o.customer_id,
  SUM(o.order_total) AS wrong_revenue
FROM orders o
JOIN order_lines l
  ON o.order_id = l.order_id
GROUP BY o.customer_id;

-- Stay at order grain: no line join needed for total revenue
SELECT
  customer_id,
  SUM(order_total) AS revenue
FROM orders
GROUP BY customer_id;

-- Or: build revenue from lines only (line grain, additive amounts)
SELECT
  o.customer_id,
  SUM(l.line_amount) AS revenue
FROM orders o
JOIN order_lines l
  ON o.order_id = l.order_id
GROUP BY o.customer_id;
