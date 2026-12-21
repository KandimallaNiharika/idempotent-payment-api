from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_new_payment():
    response = client.post(
        "/payments",
        headers={"Idempotency-Key": "TEST001"},
        json={"amount": 500}
    )

    assert response.status_code == 201
    assert response.json()["status"] == "success"


def test_duplicate_payment():
    first = client.post(
        "/payments",
        headers={"Idempotency-Key": "TEST002"},
        json={"amount": 500}
    )

    second = client.post(
        "/payments",
        headers={"Idempotency-Key": "TEST002"},
        json={"amount": 500}
    )

    assert first.json() == second.json()
    assert second.status_code == 200


def test_different_amount():
    client.post(
        "/payments",
        headers={"Idempotency-Key": "TEST003"},
        json={"amount": 500}
    )

    response = client.post(
        "/payments",
        headers={"Idempotency-Key": "TEST003"},
        json={"amount": 1000}
    )

    assert response.status_code == 409
