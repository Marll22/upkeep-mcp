"""UpKeep MCP Server."""

import asyncio
import json
import os
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import Tool, TextContent

from .client import UpKeepClient, UpKeepAPIError
from .schemas import (
    ListWorkOrdersInput,
    GetWorkOrderInput,
    CreateWorkOrderInput,
    ListAssetsInput,
    GetAssetInput,
    ListPartsInput,
    ListLocationsInput,
    ListUsersInput,
)


APP_NAME = "upkeep-mcp"
server = Server(APP_NAME)


def _check_write_enabled() -> tuple[bool, str | None]:
    enabled = os.environ.get("UPKEEP_ALLOW_WRITE", "false")
    if enabled.lower() != "true":
        return False, "write_disabled"
    return True, None


@server.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(name="list_work_orders", description="List work orders on the operator's UpKeep account with optional status filter. Standard read path for an agent triaging open maintenance work.", inputSchema={"type": "object", "properties": {"status": {"type": "string"}, "limit": {"type": "integer", "minimum": 1, "maximum": 500}}, "required": []}),
        Tool(name="get_work_order", description="Get full metadata for a single work order by id.", inputSchema={"type": "object", "properties": {"id": {"type": "string", "minLength": 1}}, "required": ["id"]}),
        Tool(name="create_work_order", description="Create a new work order on the operator's UpKeep account. Gated by UPKEEP_ALLOW_WRITE=true because every created work order shows up in the operator's queue immediately.", inputSchema={"type": "object", "properties": {"title": {"type": "string", "minLength": 1}, "description": {"type": "string"}, "asset_id": {"type": "string"}, "priority": {"type": "string"}}, "required": ["title"]}),
        Tool(name="list_assets", description="Inventory all assets visible to the operator's account.", inputSchema={"type": "object", "properties": {"limit": {"type": "integer", "minimum": 1, "maximum": 500}}, "required": []}),
        Tool(name="get_asset", description="Get full metadata for a single asset by id.", inputSchema={"type": "object", "properties": {"id": {"type": "string", "minLength": 1}}, "required": ["id"]}),
        Tool(name="list_parts", description="Inventory parts catalog with current stock levels.", inputSchema={"type": "object", "properties": {"limit": {"type": "integer", "minimum": 1, "maximum": 500}}, "required": []}),
        Tool(name="list_locations", description="Inventory the location hierarchy in UpKeep.", inputSchema={"type": "object", "properties": {}, "required": []}),
        Tool(name="list_users", description="List team members on the operator's UpKeep account. Used by an agent assigning work to identify available technicians.", inputSchema={"type": "object", "properties": {}, "required": []}),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: Any) -> list[TextContent]:
    client = UpKeepClient()
    try:
        if name == "list_work_orders":
            validated = ListWorkOrdersInput(**arguments)
            result = await client.list_work_orders(status=validated.status, limit=validated.limit)
            return [TextContent(type="text", text=json.dumps(result))]

        elif name == "get_work_order":
            validated = GetWorkOrderInput(**arguments)
            result = await client.get_work_order(id=validated.id)
            return [TextContent(type="text", text=json.dumps(result))]

        elif name == "create_work_order":
            enabled, error = _check_write_enabled()
            if not enabled:
                return [TextContent(type="text", text=json.dumps({"error": error, "message": "UPKEEP_ALLOW_WRITE must be set to 'true' to enable work order creation."}))]
            validated = CreateWorkOrderInput(**arguments)
            result = await client.create_work_order(title=validated.title, description=validated.description, asset_id=validated.asset_id, priority=validated.priority)
            return [TextContent(type="text", text=json.dumps(result))]

        elif name == "list_assets":
            validated = ListAssetsInput(**arguments)
            result = await client.list_assets(limit=validated.limit)
            return [TextContent(type="text", text=json.dumps(result))]

        elif name == "get_asset":
            validated = GetAssetInput(**arguments)
            result = await client.get_asset(id=validated.id)
            return [TextContent(type="text", text=json.dumps(result))]

        elif name == "list_parts":
            validated = ListPartsInput(**arguments)
            result = await client.list_parts(limit=validated.limit)
            return [TextContent(type="text", text=json.dumps(result))]

        elif name == "list_locations":
            _ = ListLocationsInput(**arguments)
            result = await client.list_locations()
            return [TextContent(type="text", text=json.dumps(result))]

        elif name == "list_users":
            _ = ListUsersInput(**arguments)
            result = await client.list_users()
            return [TextContent(type="text", text=json.dumps(result))]

        else:
            return [TextContent(type="text", text=json.dumps({"error": "unknown_tool", "name": name}))]

    except UpKeepAPIError as e:
        return [TextContent(type="text", text=json.dumps({"error": "upkeep_api_error", "status_code": e.status_code, "message": e.message}))]
    except Exception as e:
        return [TextContent(type="text", text=json.dumps({"error": "internal_error", "message": str(e)}))]
    finally:
        await client.close()


async def main() -> None:
    async with stdio_server() as (read_stream, write_stream):
        await server.run(read_stream, write_stream, server.create_initialization_options())


def main_sync() -> None:
    asyncio.run(main())


if __name__ == "__main__":
    main_sync()
