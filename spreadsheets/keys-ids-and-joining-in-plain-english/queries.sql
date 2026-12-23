-- Analytics Made Simple (analyticsmadesimple.com)
-- Tutorial: Keys, IDs, and joining in plain English (https://analyticsmadesimple.com/tutorials/keys-ids-and-joining-in-plain-english/)
-- License: MIT

SELECT c.name, o.order_id, o.amount
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id;
