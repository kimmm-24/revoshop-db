-- data users
INSERT INTO users (name, email, phone_number, created_at) VALUES
('Aisha Putri', 'aisha@gmail.com', '081234567801', '2026-09-02 10:15:00'),
('Budi Santoso', 'budi@gmail.com', '081234567802', '2026-09-05 14:30:00'),
('Citra Lestari', 'citra@gmail.com', '081234567803', '2026-09-12 09:05:00'),
('Dewi Anggraini', 'dewi@gmail.com', '081234567804', '2026-09-20 19:45:00'),
('Eko Prasetyo', 'eko@gmail.com', '081234567805', '2026-10-01 08:20:00'),
('Fajar Nugroho', 'fajar@gmail.com', '081234567806', '2026-10-08 21:10:00');

-- data categories
INSERT INTO categories (name) VALUES
('Electronics'),
('Stationery'),
('Home'),
('Fashion');

-- data products
-- category_id: 1 = Electronics, 2 = Stationery, 3 = Home, 4 = Fashion
INSERT INTO products (name, price, stock, category_id) VALUES
('Keyboard', 750000, 25, 1),
('Mouse', 185000, 60, 1),
('Monitor', 1950000, 12, 1),
('Headphones', 650000, 30, 1),
('Notebook', 35000, 150, 2),
('Pen Set', 42000, 120, 2),
('Marker', 9500, 0, 2),
('Desk Lamp', 225000, 40, 3),
('Chair', 1450000, 8, 3),
('Backpack', 320000, 35, 4),
('T-Shirt', 99000, 80, 4);

-- data orders
INSERT INTO orders (user_id, order_date, status) VALUES
(1, '2026-10-02', 'completed'),
(2, '2026-10-04', 'completed'),
(3, '2026-10-10', 'completed'),
(1, '2026-10-18', 'shipped'),
(4, '2026-10-25', 'shipped'),
(5, '2026-11-01', 'paid'),
(6, '2026-11-09', 'cancelled'),
(2, '2026-11-20', 'pending');

-- data order_items
INSERT INTO order_items (order_id, product_id, quantity, price) VALUES
(1, 1, 1, 750000),
(1, 2, 1, 185000),
(2, 5, 3, 35000),
(2, 6, 1, 42000),
(3, 3, 1, 1950000),
(3, 9, 1, 1450000),
(4, 4, 1, 650000),
(5, 8, 1, 225000),
(6, 7, 5, 9500),
(6, 11, 2, 99000),
(7, 10, 1, 320000),
(8, 2, 1, 185000),
(8, 5, 2, 35000);
