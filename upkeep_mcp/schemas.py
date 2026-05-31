"""Pydantic schemas for UpKeep MCP server."""

from typing import Annotated, Optional

from pydantic import BaseModel, ConfigDict, Field


class ListWorkOrdersInput(BaseModel):
    """Input schema for listing work orders."""

    model_config = {"extra": "forbid"}

    status: Annotated[
        Optional[str],
        Field(
            description="Filter by work order status (e.g., 'Open', 'Completed', 'In Progress')"
        ),
    ] = None
    limit: Annotated[
        int,
        Field(
            description="Maximum number of work orders to return",
            ge=1,
            le=100,
        ),
    ] = 50


class GetWorkOrderInput(BaseModel):
    """Input schema for getting a single work order."""

    model_config = {"extra": "forbid"}

    id: Annotated[
        str,
        Field(
            description="The unique identifier of the work order",
        ),
    ]


class CreateWorkOrderInput(BaseModel):
    """Input schema for creating a work order."""

    model_config = {"extra": "forbid"}

    title: Annotated[
        str,
        Field(
            description="The title of the work order",
            min_length=1,
            max_length=255,
        ),
    ]
    description: Annotated[
        Optional[str],
        Field(
            description="Detailed description of the work order",
        ),
    ] = None
    asset_id: Annotated[
        Optional[str],
        Field(
            description="The ID of the asset associated with this work order",
        ),
    ] = None
    priority: Annotated[
        Optional[str],
        Field(
            description="Priority level (e.g., 'Low', 'Medium', 'High', 'Critical')",
        ),
    ] = None


class ListAssetsInput(BaseModel):
    """Input schema for listing assets."""

    model_config = {"extra": "forbid"}

    limit: Annotated[
        int,
        Field(
            description="Maximum number of assets to return",
            ge=1,
            le=100,
        ),
    ] = 50


class GetAssetInput(BaseModel):
    """Input schema for getting a single asset."""

    model_config = {"extra": "forbid"}

    id: Annotated[
        str,
        Field(
            description="The unique identifier of the asset",
        ),
    ]


class ListPartsInput(BaseModel):
    """Input schema for listing parts."""

    model_config = {"extra": "forbid"}

    limit: Annotated[
        int,
        Field(
            description="Maximum number of parts to return",
            ge=1,
            le=100,
        ),
    ] = 50


class ListLocationsInput(BaseModel):
    """Input schema for listing locations."""

    model_config = {"extra": "forbid"}
    pass


class ListUsersInput(BaseModel):
    """Input schema for listing users."""

    model_config = {"extra": "forbid"}
    pass
