from flask import Flask

from config import Config

app = Flask(__name__)
app.config.from_object(Config)

from app.routes.products import products_bp  # noqa: E402

app.register_blueprint(products_bp)
