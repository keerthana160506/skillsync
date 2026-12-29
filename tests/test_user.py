import pytest
from sqlalchemy.exc import IntegrityError

from app.extensions import db
from app.models import User


def make_user(email="asha@example.com"):
    user = User(name="Asha", email=email)
    user.set_password("secret-pass-123")
    return user


def test_password_is_hashed(app):
    user = make_user()

    assert user.password_hash != "secret-pass-123"
    assert user.check_password("secret-pass-123")
    assert not user.check_password("wrong")


def test_email_is_normalized(app):
    assert make_user("  Asha@Example.COM ").email == "asha@example.com"


def test_duplicate_email_is_rejected(app):
    db.session.add(make_user())
    db.session.commit()
    db.session.add(make_user())

    with pytest.raises(IntegrityError):
        db.session.commit()