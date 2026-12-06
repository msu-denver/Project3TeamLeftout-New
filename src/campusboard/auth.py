# Description: Registration, login, and logout routes.
# Author: Soul Martin

from urllib.parse import unquote, urlsplit

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    session,
    url_for,
)
from flask_login import current_user, login_required, login_user, logout_user
from sqlalchemy.exc import SQLAlchemyError

from .extensions import db
from .services.authentication import authenticate_user
from .services.registration import RegistrationError, register_user


bp = Blueprint("auth", __name__)


@bp.route("/register", methods=["GET", "POST"])
def register():
    """Show the form and handle a new account submission."""
    if current_user.is_authenticated:
        return redirect(board_url())
    if request.method == "GET":
        return render_template("register.html", values={})

    values = {
        "name": request.form.get("name", ""),
        "email": request.form.get("email", ""),
        "role": request.form.get("role", ""),
    }
    try:
        register_user(
            name=values["name"],
            email=values["email"],
            password=request.form.get("password", ""),
            role=values["role"],
            teacher_code=request.form.get("teacher_code", ""),
            expected_code=current_app.config["TEACHER_ACCESS_CODE"],
        )
    except RegistrationError as error:
        flash(str(error), "error")
        return render_template("register.html", values=values), 400
    except SQLAlchemyError:
        # Do not include submitted account information in logs or responses.
        current_app.logger.error("Database error during account registration.")
        flash("Could not save your account. Please try again.", "error")
        return render_template("register.html", values=values), 503

    flash("Your account was created successfully.", "success")
    return redirect(url_for("auth.login"), code=303)


def board_url():
    """Use the real board when US4 is integrated; otherwise use the lobby."""
    if "posts.board" in current_app.view_functions:
        return url_for("posts.board")
    return url_for("main.dashboard")


def safe_next_url(target):
    """Accept only local paths to avoid redirecting users off the site."""
    if not target or not target.startswith("/") or target.startswith("//"):
        return None
    decoded = unquote(target)
    if decoded.startswith("//") or "\\" in decoded:
        return None
    if any(ord(char) < 32 or ord(char) == 127 for char in decoded):
        return None
    try:
        parsed = urlsplit(target)
    except ValueError:
        return None
    if parsed.scheme or parsed.netloc:
        return None
    return target


@bp.route("/login", methods=["GET", "POST"])
def login():
    """Verify credentials and establish a Flask-Login session."""
    if current_user.is_authenticated:
        return redirect(board_url())

    next_url = safe_next_url(request.args.get("next", ""))
    if request.method == "GET":
        return render_template("login.html", email="", next_url=next_url)

    email = request.form.get("email", "")
    password = request.form.get("password", "")
    next_url = safe_next_url(request.form.get("next", ""))
    try:
        user = authenticate_user(email, password)
    except SQLAlchemyError:
        db.session.rollback()
        current_app.logger.error("Database error during login.")
        flash("Could not log in right now. Please try again.", "error")
        return render_template(
            "login.html", email=email, next_url=next_url
        ), 503

    if user is None:
        flash("Incorrect email or password.", "error")
        return render_template(
            "login.html", email=email, next_url=next_url
        ), 401

    # The CSRF token has already been validated by Flask-WTF.
    session.clear()
    login_user(user)
    flash("You are now logged in.", "success")
    return redirect(next_url or board_url(), code=303)


@bp.post("/logout")
@login_required
def logout():
    """End the session; POST and CSRF protection prevent forced logout."""
    logout_user()
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("auth.login"), code=303)
