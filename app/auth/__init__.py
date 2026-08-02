from flask import Blueprint

bp = Blueprint('auth', __name__)

from current_app.auth import routes
