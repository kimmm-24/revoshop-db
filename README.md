# RevoShop Backend

Backend toko online RevoShop.

- **Checkpoint 1**: desain database PostgreSQL (`schema.sql`, `seed.sql`, `queries.sql`, `docs/erd.png`)
- **Checkpoint 2**: aplikasi Flask yang terhubung ke `revoshop_db` lewat SQLAlchemy, dengan migration Flask-Migrate

> Mulai Checkpoint 2, tabel dibuat oleh **migration** (`migrations/`), bukan lagi oleh `schema.sql`.
> File SQL Checkpoint 1 tetap disimpan sebagai dokumentasi desain awal.

## Struktur project

```
revoshop-db/
├── app/
│   ├── __init__.py        # bikin Flask app, db = SQLAlchemy(app), Migrate
│   ├── models.py          # model User, Category, Product, Order + tabel order_items
│   └── routes/
│       ├── products.py    # GET /products, GET /products/<id> (data hardcoded)
│       └── users.py       # POST /users/register, GET /users/<id>
├── migrations/            # history migration Flask-Migrate
├── docs/                  # ERD dan screenshot
├── config.py              # konfigurasi (SQLALCHEMY_DATABASE_URI)
├── run.py                 # entry point
├── seed.py                # data contoh + relasi many-to-many
├── requirements.txt
├── .env.example           # contoh isi .env
└── .flaskenv
```

## Model

| Model | Tabel | Kolom |
|---|---|---|
| User | users | id, username (unique), email (unique), password_hash, created_at, role |
| Category | categories | id, name |
| Product | products | id, name, price, stock, category_id → categories |
| Order | orders | id, user_id → users, order_date, status |
| (association table) | order_items | order_id → orders, product_id → products |

`order_items` dibuat pakai `db.Table()` dan menghubungkan `orders` dan `products` (many-to-many):
satu order bisa berisi banyak produk, dan satu produk bisa muncul di banyak order.

## Setup di laptop (Windows)

1. Install Python 3, PostgreSQL + pgAdmin 4, dan Postman.
2. Clone repo dan masuk ke foldernya:
   ```
   git clone https://github.com/<username>/revoshop-db.git
   cd revoshop-db
   ```
3. Bikin dan aktifkan virtual environment, lalu install library:
   ```
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```
4. Bikin database kosong `revoshop_db` di pgAdmin.
5. Copy `.env.example` jadi `.env`, lalu isi password PostgreSQL:
   ```
   DATABASE_URL=postgresql://postgres:PASSWORD_KAMU@localhost/revoshop_db
   ```
6. Bikin semua tabel lewat migration, lalu isi data contoh:
   ```
   flask db upgrade
   python seed.py
   ```
7. Jalankan aplikasi:
   ```
   flask run
   ```
   Aplikasi jalan di `http://127.0.0.1:5000`.

## Endpoint

| Method | URL | Keterangan |
|---|---|---|
| GET | `/products` | semua produk (hardcoded) |
| GET | `/products/<id>` | satu produk, 404 kalau tidak ada |
| POST | `/users/register` | daftar user baru (body JSON: `username`, `email`, `password`) |
| GET | `/users/<id>` | ambil user, 404 kalau tidak ada |

Contoh body register:
```json
{
  "username": "aisha",
  "email": "aisha@gmail.com",
  "password": "rahasia123"
}
```

## Migration history

1. `initial tables` — users, categories, products, orders
2. `add role to users` — kolom `role` dengan default `customer`, data lama tidak hilang
3. `add order_items association table` — tabel many-to-many orders ↔ products

## Cek relasi many-to-many di pgAdmin

```sql
SELECT o.id AS order_id, u.username, p.name AS product
FROM order_items oi
JOIN orders o   ON o.id = oi.order_id
JOIN users u    ON u.id = o.user_id
JOIN products p ON p.id = oi.product_id
ORDER BY o.id;
```
