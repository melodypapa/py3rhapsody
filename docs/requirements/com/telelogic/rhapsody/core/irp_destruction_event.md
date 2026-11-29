## SWR_ELEM_00384: IRPDestructionEvent Wrapper

**ID:** SWR_ELEM_00384
**Title:** IRPDestructionEvent wraps a sequence-diagram destruction event
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPDestructionEvent` interface represents a destruction event in a sequence diagram and extends `IRPMessage`. The interface declares no members of its own, so the wrapper adds only the meta-class registration for `"DestructionEvent"` and inherits the complete `IRPMessage` API.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_destruction_event.py:IRPDestructionEvent` (canonical package; canonical module).
**Last Changed:** 2026-11-29
