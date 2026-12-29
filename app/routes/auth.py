from flask import Blueprint, flash, redirect, render_template, request, url_for
from flask_login import login_required, login_user, logout_user

from app.forms import LoginForm, RegisterForm
from app.services.auth_service import authenticate_user, register_user

auth_bp = Blueprint("auth", __name__)


def is_safe_path(path):
    """Allow only paths on our own site, to prevent malicious redirects."""
    return bool(path) and path.startswith("/") and not path.startswith("//") and "\\" not in path


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()

    if form.validate_on_submit():
        if register_user(form.name.data, form.email.data, form.password.data):
            flash("Account created. Please log in.")
            return redirect(url_for("auth.login"))
        form.email.errors.append("This email is already registered.")

    return render_template("auth/register.html", form=form)


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    form = LoginForm()

    if form.validate_on_submit():
        user = authenticate_user(form.email.data, form.password.data)
        if user:
            login_user(user)
            next_path = request.args.get("next")
            if is_safe_path(next_path):
                return redirect(next_path)
            return redirect(url_for("main.dashboard"))
        flash("Invalid email or password.")

    return render_template("auth/login.html", form=form)


@auth_bp.route("/logout", methods=["POST"])
@login_required
def logout():
    logout_user()
    flash("You have been logged out.")
    return redirect(url_for("auth.login"))