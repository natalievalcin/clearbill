import httpx
from typing import Any
from app.config import settings

BASE_URL = "https://api.congress.gov/v3"

async def fetch_bills(limit: int = 20, offset: int = 0) -> dict[str, Any]:
    """Fetch a list of active bills from Congress.gov API"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{BASE_URL}/bill",
            params={
                "api_key": settings.congress_api_key,
                "limit": limit,
                "offset": offset,
                "format": "json",
            }
        )
        response.raise_for_status()
        return response.json()
    
async def fetch_bill_detail(
    congress: int,
    bill_type: str,
    bill_number: int
) -> dict[str, Any]:
    """Fetch a single bill's full details"""
    async with httpx.AsyncClient() as client:
        response = await client.get(
            f"{BASE_URL}/bill/{congress}/{bill_type}/{bill_number}",
            params={
                "api_key": settings.congress_api_key,
                "format": "json",
            }
        )
        response.raise_for_status()
        return response.json()