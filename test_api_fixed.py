import pytest
from httpx import AsyncClient, ASGITransport

from app.main import app
from app.config import settings


@pytest.mark.asyncio
async def test_shorten_link_with_https():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url=settings.BASE_URL,
    ) as ac:

        data = {
            "original_link": "https://www.google.com/",
        }

        response = await ac.post("/shorten", json=data)

        assert response.status_code == 200

        r_data = response.json()
        assert "short_link" in r_data
        assert isinstance(r_data["short_link"], str)


@pytest.mark.asyncio
async def test_shorten_link_without_http():
    async with AsyncClient(
        transport=ASGITransport(app=app),
        base_url=settings.BASE_URL,
    ) as ac:

        data = {
            "original_link": "google.com",
        }

        response = await ac.post("/shorten", json=data)

        assert response.status_code == 200

        r_data = response.json()
        assert "short_link" in r_data
        assert isinstance(r_data["short_link"], str)
