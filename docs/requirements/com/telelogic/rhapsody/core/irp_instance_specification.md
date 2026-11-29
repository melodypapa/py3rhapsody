## SWR_ELEM_00058: IRPInstanceSpecification Wrapper

**ID:** SWR_ELEM_00058
**Title:** IRPInstanceSpecification binds pywin32 classifier/instanceSlots properties and documents two unavailable methods
**Status:** Implemented with deviation
**Priority:** Low
**Description:**
The `IRPInstanceSpecification` JavaDoc interface represents an instance of a
classifier. The Python `IRPInstanceSpecification` shall extend `IRPModelElement`,
register itself for meta class `"InstanceSpecification"`, and expose the
classifier and instance slots.

JavaDoc `getClassifier` / `setClassifier` are documented as "get/set property
classifier" and pywin32 exposes `classifier` as a read/write property; the
wrapper exposes `@property classifier` with a setter via `get_com_property` /
`set_com_property`. JavaDoc `getInstanceSlots` is documented as "get property
instanceSlots" and is exposed as `@property instance_slots` returning an
`IRPCollection`. JavaDoc `populateSlots` is a pywin32-exposed method and keeps a
`call_com` binding. JavaDoc `addInstanceSlot` and `isRootInstanceSpecification`
are absent from the pywin32 catalog; the wrapper keeps their Java signatures as
`NotImplementedError` stubs listed in `documented_unavailable` and the stub
ledger, with no COM dispatch.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_instance_specification.py`;
the class was split out of the shared `irp_values.py` module in its own sync run.
Unit tests in the mirrored unit path use only fake COM objects and give 100%
statement/branch coverage of the wrapper. Live verification of populated getters
and `populate_slots` is blocked (no documented pywin32 API can create an instance
specification); approved skips and probe evidence are recorded in the P0 blocker
ledger.
**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_instance_specification.py:IRPInstanceSpecification
**Last Changed:** 2026-11-29
