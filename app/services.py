import requests
from app.config import settings

class CoinGeckoService:
    BASE_URL = settings.COINGECKO_BASE_URL

    @staticmethod
    def get_coins_markets(page: int = 1, per_page: int = 10, currency: str = "cad"):
        """Fetch market data for supported coins with pagination."""
        url = f"{CoinGeckoService.BASE_URL}/coins/markets"
        params = {
            "vs_currency": currency,
            "order": "market_cap_desc",
            "per_page": per_page,
            "page": page,
            "sparkline": "false"
        }
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            return {"error": "Upstream service unavailable", "details": str(e)}

    @staticmethod
    def get_coin_details(coin_id: str):
        """Retrieve detailed market data for a specific asset."""
        url = f"{CoinGeckoService.BASE_URL}/coins/{coin_id}"
        params = {
            "localization": "false",
            "tickers": "false",
            "market_data": "true",
            "community_data": "false",
            "developer_data": "false",
            "sparkline": "false"
        }
        try:
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            market_data = data.get("market_data", {}).get("current_price", {})
            return {
                "id": data.get("id"),
                "name": data.get("name"),
                "symbol": data.get("symbol"),
                "current_price_inr": market_data.get("inr"),
                "current_price_cad": market_data.get("cad")
            }
        except requests.RequestException:
            return None

    @staticmethod
    def get_categories():
        """List available asset categories."""
        url = f"{CoinGeckoService.BASE_URL}/coins/categories/list"
        try:
            response = requests.get(url, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            return {"error": str(e)}