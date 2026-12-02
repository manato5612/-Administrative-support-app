from flask import Flask, abort, request, session
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from config import Config
import hmac
import os
import secrets
from dotenv import load_dotenv

db = SQLAlchemy()
migrate = Migrate()
load_dotenv()


def _get_csrf_token():
    token = session.get('_csrf_token')
    if not token:
        token = secrets.token_urlsafe(32)
        session['_csrf_token'] = token
    return token


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    app.jinja_env.globals['csrf_token'] = _get_csrf_token

    @app.before_request
    def _csrf_protect():
        if request.method in ('POST', 'PUT', 'PATCH', 'DELETE'):
            expected = session.get('_csrf_token')
            submitted = request.form.get('csrf_token') or request.headers.get('X-CSRFToken')
            if not expected or not submitted or not hmac.compare_digest(expected, submitted):
                abort(400, description='Invalid CSRF token')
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
