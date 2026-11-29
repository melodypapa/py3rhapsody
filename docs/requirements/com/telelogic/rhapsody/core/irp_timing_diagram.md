## SWR_ELEM_00388: IRPTimingDiagram Wrapper

**ID:** SWR_ELEM_00388
**Title:** IRPTimingDiagram wraps timing diagrams in a Rhapsody model
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPTimingDiagram` JavaDoc interface represents timing diagrams in a
Rhapsody model. The Python `IRPTimingDiagram` shall extend `IRPSequenceDiagram`,
register itself for the meta class `"TimingDiagram"`, and expose its single
JavaDoc-owned member.

`isElaborated` is a pywin32 property, so the Python surface is an
`is_elaborated` `@property` with a setter, read and written through
`get_com_property` / `set_com_property` on the exact catalog name. The legacy
`get_is_elaborated` / `set_is_elaborated` method pair is removed.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_timing_diagram.py`;
the class was split out of the shared `irp_diagram_types.py` module in its own
sync run. Unit tests in the mirrored unit path use only fake COM objects and
give 100% statement/branch coverage of the wrapper. Integration tests in the
mirrored integration path create a real timing diagram and round-trip the
elaborated flag.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_timing_diagram.py:IRPTimingDiagram
**Last Changed:** 2026-11-30
