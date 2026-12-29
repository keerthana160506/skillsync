from app.extensions import db
from app.models import User

VALID = {
    "name": "Asha",
    "email": "asha@example.com",
    "password": "secret-pass-123",
    "confirm": "secret-pass-123",
}


def count_users():
    return len(db.session.scalars(db.select(User)).all())


def test_register_creates_user(app):
    response = app.test_client().post("/register", data=VALID)

    assert response.status_code == 302  # redirect
    assert count_users() == 1


def test_duplicate_email_shows_error(app):
    client = app.test_client()
    client.post("/register", data=VALID)

    response = client.post("/register", data={**VALID, "email": "ASHA@example.com"})

    assert b"already registered" in response.data
    assert count_users() == 1


def test_password_mismatch_is_rejected(app):
    app.test_client().post("/register", data={**VALID, "confirm": "different"})

    assert count_users() == 0