CREATE TABLE orders
(
  order_id INT,
  order_date DATE,
  customer_id INT,
  order_status STRING
);

INSERT INTO orders
VALUES
(1 , '2020-01-01' , 1, 'COMPLETE'),
(2 , '2020-01-01' , 2, 'COMPLETE'),
(3, '2020-01-02' , 3, 'PENDING_PAYMENT'),
(4, '2020-01-02' , 4, 'COMPLETE'),
(5, '2020-01-03' , 5, 'PENDING_PAYMENT'),
(6, '2020-01-03' , 6  , 'PENDING_PAYMENT');

SELECT * FROM orders WHERE order_status = "COMPLETE";