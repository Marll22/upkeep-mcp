# UpKeep — Product Overview & Architecture

**Target @Marll22 Repository:** `Marll22/upkeep-mcp` (alongside `pyupkeep`, `upkeep-py`, `UpKeep_Automation`)
**Category:** Mobile-first CMMS & Asset Operations Management (AOM)
**Primary Industries:** Manufacturing, Facilities, Fleet, Field Service, Property Management

## 1. Core Architecture & Data Model
UpKeep positions itself as an Asset Operations Management (AOM) platform combining CMMS, IIoT Edge sensors, Analytics, and **UpKeep Studio** (an app platform built on CMMS data).

### Primary Entities (verified from `developers.onupkeep.com`)
- **Work Orders & Requests:** Work Orders with priorities (`0=None, 1=Low, 2=Medium, 3=High`), statuses, tasks, checklists, time/cost tracking, and public/internal Work Requests.
- **Tasks vs. Checklists & Form Templates:** Structured `Form Templates` (with typed `Field` objects) and reusable checklists (including AI/Nova-assisted checklist generation) attached to PMs and work orders.
- **Assets & Locations:** Multi-level Locations (sites, buildings, areas) and Assets with parent/child hierarchy, depreciation/warranty tracking, QR/barcodes, and location-scoped user access.
- **Preventive Maintenance & Meters:** Recurring calendar-based and meter-reading-triggered PM schedules.
- **Parts, Inventory & Purchase Orders:** Parts catalog, `respectivePartQuantityUsed` tracking on WOs, Purchase Orders, Vendors (enterprise API tier), and Customers.
- **Users & Teams:** Role-based users, Teams, and per-location access controls (`Add location access for a user`).
- **Files & Webhooks:** Centralized File uploads/attachments and event-driven Webhooks.

## 2. Work Order & PM Execution
- Standardized execution via **Tasks** (lightweight action items) and **Checklists** (standardized inspection/PM forms with pass/fail/numeric inputs).
- Desktop and mobile execution with offline support, photo/file capture, and Nova AI checklist generation.

## 3. Standout Differentiators for Nuvolo Bot to Study
1. **Tasks vs. Checklists + Form Templates Model:** Separating ad-hoc tasks from structured form templates (`Field` objects) gives clean schema flexibility.
2. **UpKeep Studio:** Extensible app/workflow layer built directly on top of CMMS entities (analogous to ServiceNow scoped apps).
3. **Location-Scoped User Access API:** First-class API endpoints for assigning users to specific locations and teams.
4. **AI Checklist Builder (Nova):** Rapidly generating standardized PM checklists from asset context.

## Verified Sources
- https://developers.onupkeep.com/
- https://help.onupkeep.com/en/articles/5607585-upkeep-self-start-account-set-up
- https://upkeep.com/learning/cmms-implementation
- https://upkeep.com/blog/introducing-upkeep-studio-app-platform-built-on-your-cmms-data/