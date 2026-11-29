## SWR_ELEM_00376: IRPTransition Wrapper

**ID:** SWR_ELEM_00376
**Title:** IRPTransition wraps a statechart transition
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPTransition` interface represents a transition between state vertices in a statechart. pywin32 exposes `isOverridden`, `itsLabel`, `itsSource`, `itsStatechart`, and `itsTarget` as COM properties, so the wrapper surfaces `is_overridden` and `its_label` as read-only Python properties and `its_source`, `its_statechart`, `its_target` as read/write properties. `setItsLabel` takes three arguments, so it stays the method `set_its_label`. The remaining owned members are COM methods: `get_inherits_from`, `get_its_action`, `get_its_guard`, `get_its_trigger`, `get_of_state`, `is_default_transition`, `is_static_reaction`, `its_compound_source`, `override_inheritance`, `reset_label_inheritance`, `set_its_action`, `set_its_guard`, `set_its_trigger`, and `unoverride_inheritance`. The wrapper registers for the meta class `"Transition"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_transition.py:IRPTransition` (canonical package; canonical module).
**Last Changed:** 2026-11-29
