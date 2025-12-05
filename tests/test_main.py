from fastapi.testclient import TestClient
from app.main import app
from unittest.mock import patch

client = TestClient(app)


def test_health_check():
    with patch("requests.get") as mock_get:
        mock_get.return_value.status_code = 200
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


def test_get_coins_unauthorized():
    response = client.get("/api/v1/coins/")
    assert response.status_code == 401


def test_login_and_get_coins():
    # 1. Get Token
    login_res = client.post(
        "/token", data={"username": "testuser", "password": "password"}
    )
    token = login_res.json()["access_token"]
    headers = {"Authorization": f"Bearer {token}"}

    # 2. Mock external API and call endpoint
    with patch("app.services.CoinGeckoService.get_coins_markets") as mock_service:
        mock_service.return_value = [{"id": "bitcoin", "name": "Bitcoin"}]

        response = client.get("/api/v1/coins/?page_num=1&per_page=10", headers=headers)
        assert response.status_code == 200
        assert response.json()[0]["id"] == "bitcoin"


def test_get_specific_coin():
    login_res = client.post("/token", data={"username": "test", "password": "pw"})
    headers = {"Authorization": f"Bearer {login_res.json()['access_token']}"}

    with patch("app.services.CoinGeckoService.get_coin_details") as mock_service:
        mock_service.return_value = {
            "id": "bitcoin",
            "current_price_inr": 5000000,
            "current_price_cad": 80000,
        }
        response = client.get("/api/v1/coins/bitcoin", headers=headers)
        assert response.status_code == 200
        assert "current_price_inr" in response.json()
