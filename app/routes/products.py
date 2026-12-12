from flask import Blueprint, jsonify

products_bp = Blueprint("products", __name__)

# Hardcoded product data (warm-up, not from the database yet)
PRODUCTS = [
    {"id": 1, "name": "Keyboard", "price": 750000, "category": "Electronics", "stock": 25},
    {"id": 2, "name": "Mouse", "price": 185000, "category": "Electronics", "stock": 60},
    {"id": 3, "name": "Monitor", "price": 1950000, "category": "Electronics", "stock": 12},
    {"id": 4, "name": "Notebook", "price": 35000, "category": "Stationery", "stock": 150},
    {"id": 5, "name": "Desk Lamp", "price": 225000, "category": "Home", "stock": 40},
]


@products_bp.route("/products", methods=["GET"])
def get_products():
    return jsonify(PRODUCTS), 200


@products_bp.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    for product in PRODUCTS:
        if product["id"] == product_id:
            return jsonify(product), 200
    return jsonify({"error": "Product not found"}), 404
