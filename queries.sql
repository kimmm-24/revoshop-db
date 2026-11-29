-- 1. 5 produk paling mahal yang stoknya masih ada
SELECT * FROM products
WHERE stock > 0
ORDER BY price DESC
LIMIT 5;

-- 2. 3 order terbaru yang statusnya completed
SELECT * FROM orders
WHERE status = 'completed'
ORDER BY order_date DESC
LIMIT 3;

-- 3. produk yang harganya di bawah 100rb, dari yang paling murah
SELECT name, price FROM products
WHERE price < 100000
ORDER BY price ASC
LIMIT 10;
