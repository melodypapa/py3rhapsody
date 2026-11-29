## SWR_ELEM_00363: IRPMessagePoint Wrapper

**ID:** SWR_ELEM_00363
**Title:** IRPMessagePoint wraps a sequence-diagram message connection point
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPMessagePoint` interface represents a connection point where a message attaches to a classifier role, interaction occurrence, or interaction operator. pywin32 exposes the JavaDoc `getInteractionOccurrence`/`getInteractionOperator`/`getMessage`/`getType` accessors as read-only COM properties, so the wrapper exposes `interaction_occurrence`, `interaction_operator`, `message`, and `type` as read-only Python properties; `getClassifierRole` remains a COM method. A message point belongs to exactly one of the three model relationships, so the other two properties read as ``None``. The wrapper registers for the meta class `"MessagePoint"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_message_point.py:IRPMessagePoint` (canonical package; canonical module).
**Last Changed:** 2026-11-29
