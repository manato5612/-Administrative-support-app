from flask import Blueprint

bp = Blueprint('procedure', __name__, url_prefix='/procedure')

from app.blueprints.procedure import routes
