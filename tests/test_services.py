import pytest
from unittest.mock import patch, Mock
from app.services import CoinGeckoService
import requests


def test_get_coins_markets_success():
    # Mock successful API response
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = [{"id": "bitcoin", "symbol": "btc"}]

    with patch("requests.get", return_value=mock_response):
        result = CoinGeckoService.get_coins_markets()
        assert result[0]["id"] == "bitcoin"


def test_get_coins_markets_failure():
    # Mock API failure
    with patch("requests.get", side_effect=requests.RequestException("API Error")):
        result = CoinGeckoService.get_coins_markets()
        assert "error" in result


def test_get_coin_details_success():
    mock_response = Mock()
    mock_response.status_code = 200
    # Mock the complex nested structure CoinGecko returns
    mock_response.json.return_value = {
        "id": "bitcoin",
        "name": "Bitcoin",
        "symbol": "btc",
        "market_data": {"current_price": {"inr": 5000000, "cad": 80000}},
    }

    with patch("requests.get", return_value=mock_response):
        result = CoinGeckoService.get_coin_details("bitcoin")
        assert result["current_price_inr"] == 5000000
        assert result["current_price_cad"] == 80000


def test_get_coin_details_failure():
    with patch("requests.get", side_effect=requests.RequestException):
        result = CoinGeckoService.get_coin_details("bad-id")
        assert result is None


def test_get_categories_success():
    mock_response = Mock()
    mock_response.status_code = 200
    mock_response.json.return_value = [{"category_id": "smart-contract-platform"}]

    with patch("requests.get", return_value=mock_response):
        result = CoinGeckoService.get_categories()
        assert result[0]["category_id"] == "smart-contract-platform"


def test_get_categories_failure():
    with patch("requests.get", side_effect=requests.RequestException("Error")):
        result = CoinGeckoService.get_categories()
        assert "error" in result
