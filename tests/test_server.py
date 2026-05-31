"""Smoke tests for upkeep-mcp."""

import os
from unittest.mock import patch

import pytest

from upkeep_mcp.schemas import (
    ListWorkOrdersInput,
    GetWorkOrderInput,
    CreateWorkOrderInput,
    ListAssetsInput,
    GetAssetInput,
    ListPartsInput,
    ListLocationsInput,
    ListUsersInput,
)
from upkeep_mcp.server import _check_write_enabled, list_tools
from upkeep_mcp.client import UpKeepClient, UpKeepAPIError


@pytest.fixture(autouse=True)
def clean_env():
    original = dict(os.environ)
    for key in list(os.environ.keys()):
        if key.startswith("UPKEEP_"):
            del os.environ[key]
    yield
    os.environ.clear()
    os.environ.update(original)


@pytest.mark.asyncio
async def test_list_tools_registers_eight_tools():
    tools = await list_tools()
    names = {t.name for t in tools}
    assert names == {"list_work_orders", "get_work_order", "create_work_order", "list_assets", "get_asset", "list_parts", "list_locations", "list_users"}


@pytest.mark.asyncio
async def test_all_tools_have_descriptions():
    for t in await list_tools():
        assert t.description and len(t.description) > 20


def test_list_work_orders_defaults():
    inp = ListWorkOrdersInput()
    assert inp.status is None
    assert inp.limit == 50


def test_get_work_order_valid():
    inp = GetWorkOrderInput(id="wo-abc-123")
    assert inp.id == "wo-abc-123"


def test_create_work_order_minimal():
    inp = CreateWorkOrderInput(title="Replace bearing")
    assert inp.title == "Replace bearing"


def test_create_work_order_full():
    inp = CreateWorkOrderInput(title="Daily check", description="Inspect lubrication points", asset_id="asset-12", priority="high")
    assert inp.priority == "high"


def test_create_work_order_rejects_empty_title():
    with pytest.raises(Exception):
        CreateWorkOrderInput(title="")


def test_list_assets_default():
    assert ListAssetsInput().limit == 50


def test_get_asset_valid():
    assert GetAssetInput(id="asset-99").id == "asset-99"


def test_list_parts_default():
    assert ListPartsInput().limit == 50


def test_list_locations_empty():
    assert ListLocationsInput() is not None


def test_list_users_empty():
    assert ListUsersInput() is not None


def test_write_gate_disabled_default():
    enabled, err = _check_write_enabled()
    assert enabled is False
    assert err == "write_disabled"


def test_write_gate_enables_with_env():
    with patch.dict(os.environ, {"UPKEEP_ALLOW_WRITE": "true"}):
        enabled, err = _check_write_enabled()
        assert enabled is True
        assert err is None


def test_client_raises_if_api_key_missing():
    with patch.dict(os.environ, {}, clear=True):
        with pytest.raises(ValueError):
            UpKeepClient()


def test_client_uses_default_base_url():
    with patch.dict(os.environ, {"UPKEEP_API_KEY": "test-key"}, clear=True):
        client = UpKeepClient()
        assert "onupkeep.com" in str(client._client.base_url)


def test_upkeep_api_error_carries_status_code():
    err = UpKeepAPIError(status_code=401, message="unauthorized")
    assert err.status_code == 401
    assert err.message == "unauthorized"
