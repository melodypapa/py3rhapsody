## SWR_ELEM_00398: IRPSelection Wrapper

**ID:** SWR_ELEM_00398
**Title:** IRPSelection wraps diagram selection operations
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPSelection` interface contains methods for cutting, copying,
pasting, and deleting graphic elements on diagrams. pywin32 exposes these as
methods plus a read-only `interfaceName` property, mirrored by the Python
surface.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_selection.py:IRPSelection` (canonical package).
**Last Changed:** 2026-11-30
