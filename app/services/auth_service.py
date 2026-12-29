from app.extensions import db
from app.models import User


def register_user(name, email, password):
    """Create a user. Return None if the email is already taken."""
    email = email.strip().lower()
    if db.session.scalar(db.select(User).filter_by(email=email)):
        return None

    user = User(name=name.strip(), email=email)
    user.set_password(password)
    db.session.add(user)
    db.session.commit()
    return user