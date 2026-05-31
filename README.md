markdown
# UpKeep MCP Server

An MCP (Model Context Protocol) server that provides AI agents with tools to interact with the UpKeep REST API—the mobile-first CMMS (Computerized Maintenance Management System) for frontline maintenance teams.

## Overview

This server wraps the [UpKeep REST API](https://developers.onupkeep.com/) and exposes 8 tools for managing:

- **Work Orders** - Create and list maintenance work orders
- **Assets** - List and retrieve asset information
- **Parts** - List available parts/inventory
- **Locations** - List facility locations
- **Users** - List team members

## Requirements

- **Python 3.11+**
- **UpKeep Enterprise Plan** - API access requires an Enterprise-tier subscription. [Contact UpKeep](https://upkeep.com/enterprise/) for access.

## Installation
