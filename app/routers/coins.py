from fastapi import APIRouter, Depends, HTTPException, Query
from app.auth import verify_token
from app.services import CoinGeckoService

router = APIRouter(
    prefix="/api/v1/coins",
    tags=["Coins"],
    dependencies=[Depends(verify_token)],  # Protects all endpoints
)


@router.get("/")
def list_coins(
    page_num: int = Query(1, ge=1, description="Page number"),
    per_page: int = Query(10, ge=1, le=250, description="Items per page"),
):
    """
    List all coins with market data.
    """
    # We fetch CAD by default, but CoinGecko allows multiple.
    # For this exercise, we will fetch generic market data.
    data = CoinGeckoService.get_coins_markets(page=page_num, per_page=per_page)
    return data


@router.get("/categories")
def list_categories():
    """
    List coin categories[cite: 9].
    """
    return CoinGeckoService.get_categories()


@router.get("/{coin_id}")
def get_coin(coin_id: str):
    """
    List specific coin with INR and CAD market data[cite: 10, 11].
    """
    data = CoinGeckoService.get_coin_details(coin_id)
    if not data:
        raise HTTPException(status_code=404, detail="Coin not found")
    return data
