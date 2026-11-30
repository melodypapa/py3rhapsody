## SWR_ELEM_00410: IRPowListListener Wrapper

**ID:** SWR_ELEM_00410
**Title:** IRPowListListener wraps an OW list-listener callback
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPowListListener` interface exposes a double-click notification
and an object-ID setter. pywin32 exposes `DblClickNotify`/`SetObjID` as methods
and `interfaceName` as a property. No live fixture exists because the pane
manager accessor faults.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/ir_pow_list_listener.py:IRPowListListener` (canonical package).
**Last Changed:** 2026-11-30
