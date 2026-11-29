## SWR_ELEM_00379: IRPInteractionOccurrence Wrapper

**ID:** SWR_ELEM_00379
**Title:** IRPInteractionOccurrence wraps a reference to another interaction
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPInteractionOccurrence` interface represents a reference from one sequence diagram to another interaction. pywin32 exposes both JavaDoc accessors as COM properties, so `message_points` is a read-only Python property returning `IRPCollection`, and `reference_sequence_diagram` is a read/write Python property returning `IRPSequenceDiagram`. The wrapper registers for the meta class `"InteractionOccurrence"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_interaction_occurrence.py:IRPInteractionOccurrence` (canonical package; canonical module).
**Last Changed:** 2026-11-29
