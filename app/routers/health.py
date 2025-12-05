from fastapi import APIRouter
import requests
from app.config import settings

router = APIRouter(tags=["System"])


@router.get("/health")
def health_check():
    """
    Checks status of API and 3rd party service (CoinGecko).
    """
    coingecko_status = "down"
    try:
        r = requests.get(f"{settings.COINGECKO_BASE_URL}/ping", timeout=5)
        if r.status_code == 200:
            coingecko_status = "up"
    except:
        pass

    return {
        "status": "healthy",
        "version": "1.0.0",
        "external_service": {"name": "CoinGecko", "status": coingecko_status},
    }
