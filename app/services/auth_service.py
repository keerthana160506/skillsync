from app.extensions import db
from app.models import User


def find_user(email):
    return db.session.scalar(db.select(User).filter_by(email=email.strip().lower()))


def register_user(name, email, password):
    """Create a user. Return None if the email is already taken."""
    if find_user(email):
        return None

    user = User(name=name.strip(), email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user


def authenticate_user(email, password):
    """Return the user if the email and password match, otherwise None."""
    user = find_user(email)
    if user and user.check_password(password):
        return user
    return None