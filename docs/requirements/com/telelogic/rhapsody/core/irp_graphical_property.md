## SWR_ELEM_00362: IRPGraphicalProperty Wrapper

**ID:** SWR_ELEM_00362
**Title:** IRPGraphicalProperty wraps a named graphical property
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPGraphicalProperty` interface exposes one graphical property of an element as three read-only values: the interface name, the key, and the value. pywin32 exposes the JavaDoc `getInterfaceName`/`getKey`/`getValue` accessors as bare COM properties, so the wrapper exposes `interface_name`, `key`, and `value` as read-only Python properties and registers for the meta class `"GraphicalProperty"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_graphical_property.py:IRPGraphicalProperty` (canonical package; canonical module).
**Last Changed:** 2026-11-29
