"""UpKeep API client for the MCP server."""

from __future__ import annotations

import os
from typing import Any

import httpx


class UpKeepAPIError(Exception):
    """Exception raised for UpKeep API errors."""

    def __init__(self, status_code: int, message: str) -> None:
        self.status_code = status_code
        self.message = message
        super().__init__(f"UpKeep API error ({status_code}): {message}")


class UpKeepClient:
    """Async client for the UpKeep REST API."""

    def __init__(
        self,
        api_key: str | None = None,
        base_url: str | None = None,
        timeout: float = 60.0,
    ) -> None:
        """Initialize the UpKeep client.

        Args:
            api_key: UpKeep API token. Defaults to UPKEEP_API_KEY env var.
            base_url: UpKeep API base URL. Defaults to UPKEEP_API_BASE env var
                or https://api.onupkeep.com/v2.
            timeout: Request timeout in seconds. Defaults to 60.
        """
        self.api_key = api_key or os.environ.get("UPKEEP_API_KEY", "")
        self.base_url = base_url or os.environ.get(
            "UPKEEP_API_BASE", "https://api.onupkeep.com/v2"
        )
        self.timeout = timeout

        if not self.api_key:
            raise ValueError("API key is required. Set UPKEEP_API_KEY environment variable.")

        self._client = httpx.AsyncClient(
            base_url=self.base_url,
            timeout=httpx.Timeout(self.timeout),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
            },
        )

    async def close(self) -> None:
        """Close the HTTP client."""
        await self._client.aclose()

    async def _request(
        self,
        method: str,
        path: str,
        **kwargs: Any,
    ) -> dict[str, Any]:
        """Make an HTTP request to the UpKeep API.

        Args:
            method: HTTP method (GET, POST, etc.).
            path: API endpoint path.
            **kwargs: Additional arguments to pass to httpx request.

        Returns:
            JSON response as a dictionary.

        Raises:
            UpKeepAPIError: If the API returns an error status code.
        """
        response = await self._client.request(method, path, **kwargs)

        if response.status_code >= 400:
            try:
                error_data = response.json()
                error_message = error_data.get("message", response.text)
            except Exception:
                error_message = response.text

            raise UpKeepAPIError(response.status_code, error_message)

        return response.json()

    # Work Orders

    async def list_work_orders(
        self,
        status: str | None = None,
        limit: int = 50,
    ) -> dict[str, Any]:
        """List work orders.

        Args:
            status: Filter by work order status.
            limit: Maximum number of results to return.

        Returns:
            API response containing work orders list.
        """
        params: dict[str, Any] = {"limit": limit}
        if status:
            params["status"] = status

        return await self._request("GET", "/workOrders", params=params)

    async def get_work_order(self, work_order_id: str) -> dict[str, Any]:
        """Get a specific work order by ID.

        Args:
            work_order_id: The ID of the work order.

        Returns:
            API response containing the work order details.
        """
        return await self._request("GET", f"/workOrders/{work_order_id}")

    async def create_work_order(
        self,
        title: str,
        description: str | None = None,
        asset_id: str | None = None,
        priority: str | None = None,
    ) -> dict[str, Any]:
        """Create a new work order.

        Args:
            title: Title of the work order.
            description: Description of the work order.
            asset_id: ID of the asset to associate with the work order.
            priority: Priority level for the work order.

        Returns:
            API response containing the created work order.
        """
        data: dict[str, Any] = {"title": title}
        if description:
            data["description"] = description
        if asset_id:
            data["assetId"] = asset_id
        if priority:
            data["priority"] = priority

        return await self._request("POST", "/workOrders", json=data)

    # Assets

    async def list_assets(self, limit: int = 50) -> dict[str, Any]:
        """List assets.

        Args:
            limit: Maximum number of results to return.

        Returns:
            API response containing assets list.
        """
        return await self._request("GET", "/assets", params={"limit": limit})

    async def get_asset(self, asset_id: str) -> dict[str, Any]:
        """Get a specific asset by ID.

        Args:
            asset_id: The ID of the asset.

        Returns:
            API response containing the asset details.
        """
        return await self._request("GET", f"/assets/{asset_id}")

    # Parts

    async def list_parts(self, limit: int = 50) -> dict[str, Any]:
        """List parts.

        Args:
            limit: Maximum number of results to return.

        Returns:
            API response containing parts list.
        """
        return await self._request("GET", "/parts", params={"limit": limit})

    # Locations

    async def list_locations(self) -> dict[str, Any]:
        """List locations.

        Returns:
            API response containing locations list.
        """
        return await self._request("GET", "/locations")

    # Users

    async def list_users(self) -> dict[str, Any]:
        """List users.

        Returns:
            API response containing users list.
        """
        return await self._request("GET", "/users")
