from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config
import os
from dotenv import load_dotenv

db = SQLAlchemy()
migrate = Migrate()
load_dotenv()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    # データベース登録
    # .envから取得
    user = os.getenv('DB_USER', 'root')
    pw = os.getenv('DB_PASSWD', '')
    host = os.getenv('DB_HOST', 'localhost')
    name = os.getenv('DB_NAME', 'team5')
    port = os.getenv('DB_PORT', '3306')
    # dbに入るための処理
    app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{user}:{pw}@{host}:{port}/{name}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    db.init_app(app)
    migrate.init_app(app,db)
    from . import models

    # Blueprint の登録
    from app.blueprints.main import bp as main_bp
    from app.blueprints.procedure import bp as procedure_bp
    from app.blueprints.account import bp as account_bp
    from app.blueprints.auth import bp as auth_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(procedure_bp)
    app.register_blueprint(account_bp)
    app.register_blueprint(auth_bp)

    return app
