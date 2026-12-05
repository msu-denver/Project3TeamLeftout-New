# Description: Registration routes; login and logout will be added in US2.
# Author: Soul Martin

from flask import (
    Blueprint,
    current_app,
    flash,
    redirect,
    render_template,
    request,
    url_for,
)
from sqlalchemy.exc import SQLAlchemyError

from .services.registration import RegistrationError, register_user


bp = Blueprint("auth", __name__)


@bp.route("/register", methods=["GET", "POST"])
def register():
    """Show the form and handle a new account submission."""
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
    # US2 can change this redirect to auth.login when that route exists.
    return redirect(url_for("main.index"), code=303)
