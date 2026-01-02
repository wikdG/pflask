from flask import Blueprint

bp = Blueprint('auth', __name__, url_prefix='/auth')

from flaskBlog.auth import routes
from flaskBlog.auth.routes import login_required
