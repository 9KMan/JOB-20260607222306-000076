"""Ingestion service for fetching data from external APIs."""

import httpx
from typing import Optional


class IngestionService:
    """Service for ingesting data from multiple API sources."""

    def __init__(self, api_sources: list[str] = None):
        """Initialize IngestionService.

        Args:
            api_sources: List of API endpoint URLs to fetch from.
        """
        self.api_sources = api_sources or []

    async def fetch_from_api(self, url: str, headers: dict = None) -> dict:
        """Fetch data from a single API endpoint.

        Args:
            url: The URL to fetch from.
            headers: Optional HTTP headers.

        Returns:
            JSON data from the API response.
        """
        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.get(url, headers=headers or {})
            response.raise_for_status()
            return response.json()

    async def fetch_all_apis(self) -> list[dict]:
        """Fetch data from all configured API sources.

        Returns:
            List of all records fetched from APIs.
        """
        results = []
        for url in self.api_sources:
            try:
                data = await self.fetch_from_api(url)
                if isinstance(data, list):
                    results.extend(data)
                else:
                    results.append(data)
            except Exception:
                continue
        return results