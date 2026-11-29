import pytest

from app.main import create_app


@pytest.fixture()
def client():
    return create_app().test_client()


def test_health(client):
    res = client.get("/health")
    assert res.status_code == 200
    assert res.get_json() == {"status": "ok"}


def test_sum_ok(client):
    res = client.get("/api/sum?a=2&b=3")
    assert res.status_code == 200
    assert res.get_json()["result"] == 5


def test_sum_invalid_input(client):
    res = client.get("/api/sum?a=abc&b=3")
    assert res.status_code == 400
