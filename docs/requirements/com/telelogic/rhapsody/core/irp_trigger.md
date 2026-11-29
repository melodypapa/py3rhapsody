## SWR_ELEM_00380: IRPTrigger Wrapper

**ID:** SWR_ELEM_00380
**Title:** IRPTrigger wraps the trigger portion of a transition
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPTrigger` interface represents the trigger of a statechart transition. pywin32 exposes `getBody`/`setBody` as the COM property `body`, so the wrapper surfaces `body` as a read/write Python property. The remaining owned members are COM methods: `get_its_operation` wraps the operation as an `IRPInterfaceItem` (or None), `is_operation` and `is_timeout` return `int` flags. The wrapper registers for the meta class `"Trigger"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_trigger.py:IRPTrigger` (canonical package; canonical module).
**Last Changed:** 2026-11-29
