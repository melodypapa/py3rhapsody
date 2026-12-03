## SWR_ELEM_00401: IRPSearchManager Wrapper

**ID:** SWR_ELEM_00401
**Title:** IRPSearchManager wraps model search operations
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPSearchManager` interface creates search queries and runs
searches. pywin32 exposes the operations as capital-prefixed COM methods plus a
read-only `interfaceName` property. A module-level dispatch cast preserves the
concrete COM interface.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_search_manager.py:IRPSearchManager` (canonical package).
**Last Changed:** 2026-11-30
