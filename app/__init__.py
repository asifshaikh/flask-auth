from flask import Flask
from .extensions import db, migrate, bcrypt, jwt
from .models import User
import os
from .routes.auth_routes import auth_bp

def create_app():
    app = Flask(__name__)

    ## Load Configurations
    app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY')
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY')

    ## Initialize Extensions
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    migrate.init_app(app, db)

    ## Register Blueprints
    app.register_blueprint(auth_bp,url_prefix="/auth")

    return app



