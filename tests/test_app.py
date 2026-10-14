
from app import app


def test_home_returns_successful_response():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert response.get_data(as_text=True) == (
        "DevOps Environment Setup Successful!"
    )

