## SWR_ELEM_00378: IRPInteractionOperator Wrapper

**ID:** SWR_ELEM_00378
**Title:** IRPInteractionOperator wraps a combined fragment
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPInteractionOperator` interface represents a combined fragment (interaction operator) in a sequence diagram. pywin32 exposes `getInteractionOperands` and the `getInteractionType`/`setInteractionType` pair as COM properties, so `interaction_operands` is a read-only Python property returning `IRPCollection` and `interaction_type` is a read/write Python property. The wrapper registers for the meta class `"InteractionOperator"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_interaction_operator.py:IRPInteractionOperator` (canonical package; canonical module).
**Last Changed:** 2026-11-29
