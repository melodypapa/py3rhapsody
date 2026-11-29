## SWR_ELEM_00060: IRPInstanceSlot Wrapper

**ID:** SWR_ELEM_00060
**Title:** IRPInstanceSlot binds pywin32 slotProperty/values properties
**Status:** Implemented with deviation
**Priority:** Low
**Description:**
The `IRPInstanceSlot` JavaDoc interface represents one property slot of an
instance specification. The Python `IRPInstanceSlot` shall extend
`IRPModelElement`, register itself for meta class `"InstanceSlot"`, and expose
the slot property and its values.

JavaDoc `getSlotProperty` / `setSlotProperty` are documented as "get/set
property slotProperty" and pywin32 exposes `slotProperty` as a read/write
property; the wrapper exposes `@property slot_property` with a setter via
`get_com_property` / `set_com_property`. JavaDoc `getValues` is documented as
"get property values" and is exposed as `@property values` returning an
`IRPCollection`. `addElementValue` and `addStringValue` remain method-shaped
`call_com` bindings matching pywin32.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_instance_slot.py`;
the class was split out of the shared `irp_values.py` module in its own sync run.
Unit tests in the mirrored unit path use only fake COM objects and give 100%
statement/branch coverage of the wrapper. Live verification is blocked because
no documented pywin32 API creates an instance slot; approved skips and probe
evidence are recorded in the P0 blocker ledger.
**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_instance_slot.py:IRPInstanceSlot
**Last Changed:** 2026-11-29
