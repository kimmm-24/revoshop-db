from flask import Flask
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy

from config import Config

app = Flask(__name__)
app.config.from_object(Config)

db = SQLAlchemy(app)
migrate = Migrate(app, db)

from app import models  # noqa: E402,F401
from app.routes.products import products_bp  # noqa: E402
from app.routes.users import users_bp  # noqa: E402

app.register_blueprint(products_bp)
app.register_blueprint(users_bp)
