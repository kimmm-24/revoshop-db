"""Insert sample categories, products and orders, and link orders to products
through the order_items association table (many-to-many).

Run once, after `flask db upgrade`:  python seed.py
"""
from werkzeug.security import generate_password_hash

from app import app, db
from app.models import Category, Order, Product, User

with app.app_context():
    if Category.query.first():
        print("Sample data already exists, nothing to do.")
        raise SystemExit

    # Users: reuse the ones registered through the API, add two more if needed
    users = User.query.order_by(User.id).all()
    if len(users) < 2:
        for name in ["citra", "dewi"]:
            user = User(
                username=name,
                email=f"{name}@gmail.com",
                password_hash=generate_password_hash("password123"),
            )
            db.session.add(user)
            users.append(user)

    electronics = Category(name="Electronics")
    stationery = Category(name="Stationery")
    home = Category(name="Home")
    db.session.add_all([electronics, stationery, home])

    keyboard = Product(name="Keyboard", price=750000, stock=25, category=electronics)
    mouse = Product(name="Mouse", price=185000, stock=60, category=electronics)
    monitor = Product(name="Monitor", price=1950000, stock=12, category=electronics)
    notebook = Product(name="Notebook", price=35000, stock=150, category=stationery)
    pen_set = Product(name="Pen Set", price=42000, stock=120, category=stationery)
    desk_lamp = Product(name="Desk Lamp", price=225000, stock=40, category=home)
    db.session.add_all([keyboard, mouse, monitor, notebook, pen_set, desk_lamp])

    # Each order is linked to MULTIPLE products through order_items
    order1 = Order(user=users[0], status="completed", products=[keyboard, mouse, monitor])
    order2 = Order(user=users[1], status="paid", products=[notebook, pen_set])
    order3 = Order(user=users[0], status="pending", products=[mouse, desk_lamp])
    db.session.add_all([order1, order2, order3])

    db.session.commit()

    for order in [order1, order2, order3]:
        names = ", ".join(product.name for product in order.products)
        print(f"Order {order.id} (user {order.user.username}): {names}")
