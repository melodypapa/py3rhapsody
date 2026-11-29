## SWR_ELEM_00383: IRPInteractionOperand Wrapper

**ID:** SWR_ELEM_00383
**Title:** IRPInteractionOperand wraps a combined-fragment operand
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPInteractionOperand` interface represents one operand of a combined fragment in a sequence diagram and extends `IRPCollaboration`. pywin32 exposes `containedMessages` as a read-only COM property and the `getInteractionConstraint`/`setInteractionConstraint` pair as the writable `interactionConstraint` property, so the wrapper surfaces `contained_messages` as a read-only `IRPCollection` property and `interaction_constraint` as a read/write string property. The wrapper registers for the meta class `"InteractionOperand"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_interaction_operand.py:IRPInteractionOperand` (canonical package; canonical module).
**Last Changed:** 2026-11-29
