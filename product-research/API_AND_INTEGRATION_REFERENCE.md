# UpKeep — API & Integration Reference

## 1. Authentication & Tokens
- **Official Docs:** `https://developers.onupkeep.com/` (full HTML reference saved in `specs/upkeep-api-reference.html`, 965 KB).
- **Authentication:** Organization API Tokens (with Verify Token / Revoke Token endpoints) or session-based `Log In` / `Log Out` (`Session-Token` header).

## 2. Core API Resource Groups (from `developers.onupkeep.com`)
- **Auth & Tokens:** Organization API Tokens, Verify Token, Revoke Token, Log In, Log Out
- **Users & Teams:** CRUD Users, Add location access for a user, CRUD Teams, Add/Remove Users from Team
- **Customers & Vendors:** CRUD Customers, CRUD Vendors (Enterprise plan)
- **Form Templates & Files:** CRUD Form Templates (typed `Field` objects), Upload/Get Files
- **Work Orders, Requests & PMs:** CRUD Work Orders, Priorities (`0–3`), Tasks/Checklists, Parts usage (`respectivePartQuantityUsed`), Requests
- **Assets, Locations, Meters, Parts & Purchase Orders:** Full CRUD + pagination + Webhooks

## 3. Collected Specs & Public Code
- `specs/upkeep-api-reference.html` — Full official UpKeep API Reference HTML (965 KB).
- `code/pipedream-upkeep/` — Unpacked from npm `@pipedream/upkeep@0.1.1` (`upkeep.app.mjs`, `common/utils.mjs`).

Additional forked repos in `@Marll22`:
- `Marll22/upkeep-mcp`
- `Marll22/pyupkeep`
- `Marll22/upkeep-py`
- `Marll22/UpKeep_Automation`

## Verified Sources
- https://developers.onupkeep.com/
- https://apis.io/providers/upkeep/
- https://registry.npmjs.org/@pipedream/upkeep