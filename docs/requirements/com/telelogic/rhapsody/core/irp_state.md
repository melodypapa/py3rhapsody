## SWR_ELEM_00397: IRPState Wrapper

**ID:** SWR_ELEM_00397
**Title:** IRPState wraps statechart states and their actions, transitions, and substructure
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPState` interface represents a state in a statechart and extends `IRPStateVertex`. The Python `IRPState` shall extend `IRPStateVertex`, register for COM meta class `"State"`, and expose its JavaDoc-owned members with snake_case names. The pywin32 property-shaped members are exposed as Python properties: read/write `entry_action`, `exit_action`, `its_swimlane`, `reference_to_activity`, and `state_type`; read-only `default_transition`, `is_overridden`, `is_reference_activity`, `its_statechart`, `nested_statechart`, and `sub_state_vertices`. The JavaDoc `createSubStatechart` member is absent from the registered pywin32 interface, so `create_sub_statechart` raises `NotImplementedError` before COM dispatch and is listed in `documented_unavailable`; the deprecated but catalog-exposed `createNestedStatechart` remains bound as `create_nested_statechart`. Every other COM binding calls exactly one catalogued member using `call_com` for methods or the COM property helpers for properties.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_state.py:IRPState` (split out of `irp_statemachine.py`; canonical package move completed; direct pywin32 members and property shapes verified against the registered typelib; one JavaDoc-only member documented as unavailable).
**Last Changed:** 2026-11-30
