## SWR_ELEM_00402: IRPowPaneMgr Wrapper

**ID:** SWR_ELEM_00402
**Title:** IRPowPaneMgr wraps the OW pane manager
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPowPaneMgr` interface exposes pane/tab notifications and OW
listener lookups. pywin32 exposes `AddTabNotify`/`CloseTabNotify` as methods,
the listener lookups as `getOW*Listener` methods, and `interfaceName` as a
property. No live fixture exists because `IRPApplication.getOWPaneMgr` is
documented "For internal use only".
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/ir_pow_pane_mgr.py:IRPowPaneMgr` (canonical package).
**Last Changed:** 2026-11-30
