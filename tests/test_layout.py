def test_home_page_links_stylesheet(app):
    response = app.test_client().get("/")

    assert response.status_code == 200
    assert b"css/style.css" in response.data


def test_stylesheet_is_served(app):
    response = app.test_client().get("/static/css/style.css")

    assert response.status_code == 200
    response.close()