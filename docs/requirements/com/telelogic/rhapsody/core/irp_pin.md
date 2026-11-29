## SWR_ELEM_00366: IRPPin Wrapper

**ID:** SWR_ELEM_00366
**Title:** IRPPin wraps an action pin or activity parameter
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPPin` interface represents an action pin added to an action or an activity parameter added to an action block in an activity diagram, and extends `IRPConnector`. pywin32 exposes the JavaDoc `getIsParameter`/`setIsParameter`, `getPinDirection`/`setPinDirection`, and `getPinType`/`setPinType` accessors as writable COM properties, so the wrapper exposes `is_parameter`, `pin_direction`, and `pin_type` as read/write Python properties and registers for the meta class `"Pin"`. Native pin creation is a recorded P0 blocker: the documented `addActivityParameter` factory returns `None` on this Rhapsody build, so only the wrapper's property bindings are unit-verified.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_pin.py:IRPPin` (canonical package; canonical module).
**Last Changed:** 2026-11-29
