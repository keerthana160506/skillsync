from app.services.auth_service import register_user

LOGIN = {"email": "asha@example.com", "password": "secret-pass-123"}


def make_client(app):
    register_user("Asha", LOGIN["email"], LOGIN["password"])
    return app.test_client()


def test_dashboard_requires_login(app):
    response = app.test_client().get("/dashboard")

    assert response.status_code == 302
    assert "/login" in response.location


def test_login_and_logout(app):
    client = make_client(app)

    client.post("/login", data=LOGIN)
    assert b"Welcome, Asha" in client.get("/dashboard").data

    client.post("/logout")
    assert client.get("/dashboard").status_code == 302


def test_wrong_password_is_rejected(app):
    client = make_client(app)

    response = client.post("/login", data={**LOGIN, "password": "wrong-pass"})

    assert b"Invalid email or password" in response.data


def test_external_redirect_is_ignored(app):
    client = make_client(app)

    response = client.post("/login?next=https://evil.example", data=LOGIN)

    assert response.location == "/dashboard"