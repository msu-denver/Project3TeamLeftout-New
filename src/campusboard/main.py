# Description: Public landing page and protected temporary message-board lobby.
# Author: Soul Martin

from flask import Blueprint, render_template
from flask_login import login_required


bp = Blueprint("main", __name__)


@bp.get("/")
def index():
    """Show the public welcome page."""
    return render_template("index.html")


@bp.get("/dashboard")
@login_required
def dashboard():
    """Show a protected landing page until US4 provides the message board."""
    return render_template("dashboard.html")
