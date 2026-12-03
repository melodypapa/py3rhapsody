## SWR_ELEM_00396: IRPStateVertex Wrapper

**ID:** SWR_ELEM_00396
**Title:** IRPStateVertex wraps the elements shared by states and statechart connectors
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPStateVertex` interface represents the characteristics shared by statechart elements such as states, join/fork connectors, and condition connectors. The Python `IRPStateVertex` shall extend `IRPModelElement`, register for COM meta class `"StateVertex"`, and expose its seven JavaDoc-owned members with snake_case names. The JavaDoc `getParent`/`setParent` pair maps to the single read/write pywin32 `parent` property, exposed as the Python `parent` property. `addFlow`, `addTransition`, `deleteTransition`, `getInTransitions`, and `getOutTransitions` remain methods backed by their exact catalog members. Every binding shall call exactly one catalogued pywin32 member using `call_com` for methods or the COM property helpers for the `parent` property; no runtime name probing or Java-name fallback is permitted.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_state_vertex.py:IRPStateVertex` (split out of `irp_statemachine.py`; canonical package move completed; direct pywin32 members and property shapes verified against the registered typelib).
**Last Changed:** 2026-11-30
