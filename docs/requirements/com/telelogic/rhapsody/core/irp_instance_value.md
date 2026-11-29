## SWR_ELEM_00061: IRPInstanceValue Wrapper

**ID:** SWR_ELEM_00061
**Title:** IRPInstanceValue exposes its model-element value through the pywin32 value property
**Status:** Implemented
**Priority:** Low
**Description:**
The `IRPInstanceValue` JavaDoc interface is used in contexts where a single
model element must be stored. The Python `IRPInstanceValue` shall extend
`IRPValueSpecification`, register itself for meta class `"InstanceValue"`, and
expose the stored model element.

Pywin32 exposes the JavaDoc `getValue` / `setValue` pair as a single read/write
`value` property, so the wrapper uses `get_com_property` and
`set_com_property` and exposes it as `@property` with a setter. The getter
wraps the returned COM element via `IRPModelElement.wrap`.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_instance_value.py`;
the class was split out of the shared `irp_values.py` module in its own sync run.
Unit tests in the mirrored unit path use only fake COM objects and give 100%
statement/branch coverage of the wrapper. The mirrored integration test creates
a real attribute with multiplicity `0..*`, adds a real model element default
value through `IRPVariable.addElementDefaultValue`, asserts the retrieved value
is the same element, and deletes the owning package during cleanup.
**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_instance_value.py:IRPInstanceValue
**Last Changed:** 2026-11-29
