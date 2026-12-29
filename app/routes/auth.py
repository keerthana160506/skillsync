from flask import Blueprint, flash, redirect, render_template, url_for

from app.forms import RegisterForm
from app.services.auth_service import register_user

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    form = RegisterForm()

    if form.validate_on_submit():  # True only for a valid POST
        if register_user(form.name.data, form.email.data, form.password.data):
            flash("Account created.")
            return redirect(url_for("main.index"))
        form.email.errors.append("This email is already registered.")

    return render_template("auth/register.html", form=form)