# RevoShop Database

Database PostgreSQL untuk RevoShop 

## Tabel

| Tabel | Isi | Primary key | Foreign key |
|---|---|---|---|
| users | data pembeli | user_id | - |
| categories | kategori produk | category_id | - |
| products | barang yang dijual | product_id | category_id -> categories |
| orders | order dari user | order_id | user_id -> users |
| order_items | barang di dalam tiap order (junction table) | order_item_id | order_id -> orders, product_id -> products |

## ERD

![ERD](docs/ERD REVOSHOP.png)

## Isi folder

- `schema.sql` : bikin semua tabel
- `seed.sql` : isi data contoh
- `queries.sql` : contoh query (WHERE, ORDER BY, LIMIT)
- `docs/erd.png` : gambar ERD dari pgAdmin

## Cara setup di laptop

1. Install PostgreSQL dan pgAdmin 4.
2. Clone repo ini:
   ```
   git clone https://github.com/<username>/revoshop-db.git
   ```
3. Buka pgAdmin, login pakai password user `postgres`.
4. Klik kanan **Databases** -> **Create** -> **Database...**, kasih nama `revoshop_db`, lalu **Save**.
5. Klik `revoshop_db` -> **Tools** -> **Query Tool**.
6. Buka dan jalankan file sesuai urutan ini (tekan F5):
   1. `schema.sql`
   2. `seed.sql`
   3. `queries.sql`

Bisa juga lewat terminal:
```
psql -U postgres -d revoshop_db -f schema.sql
psql -U postgres -d revoshop_db -f seed.sql
psql -U postgres -d revoshop_db -f queries.sql
```

## Cek data

```sql
SELECT COUNT(*) FROM users;        -- 6
SELECT COUNT(*) FROM categories;   -- 4
SELECT COUNT(*) FROM products;     -- 11
SELECT COUNT(*) FROM orders;       -- 8
SELECT COUNT(*) FROM order_items;  -- 13
```


