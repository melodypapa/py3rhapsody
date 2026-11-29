## SWR_ELEM_00382: IRPGuard Wrapper

**ID:** SWR_ELEM_00382
**Title:** IRPGuard wraps a transition guard condition
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPGuard` interface represents the guard condition of a statechart transition. pywin32 exposes `getBody`/`setBody` as the COM property `body`, so the wrapper surfaces `body` as a read/write Python property. The wrapper registers for the meta class `"Guard"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_guard.py:IRPGuard` (canonical package; canonical module).
**Last Changed:** 2026-11-29
