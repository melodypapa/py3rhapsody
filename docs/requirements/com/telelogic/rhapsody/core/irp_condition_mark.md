## SWR_ELEM_00360: IRPConditionMark Wrapper

**ID:** SWR_ELEM_00360
**Title:** IRPConditionMark wraps a sequence-diagram condition mark
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPConditionMark` interface represents condition marks in sequence diagrams and extends `IRPMessage`. It declares no members of its own, so the Python wrapper inherits the full `IRPMessage` and `IRPModelElement` surface and registers for the meta class `"ConditionMark"`. Live verification covers that registration on a condition mark created through `IRPCollaboration.addConditionMark`; inherited behavior is verified by the `IRPMessage`/`IRPModelElement` mirrored tests.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_condition_mark.py:IRPConditionMark` (canonical package; inherited bindings only).
**Last Changed:** 2026-11-29
