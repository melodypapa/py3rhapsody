## SWR_ELEM_00386: IRPActivityDiagram Wrapper

**ID:** SWR_ELEM_00386
**Title:** IRPActivityDiagram wraps activity diagrams in a Rhapsody model
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPActivityDiagram` JavaDoc interface represents activity diagrams in
Rhapsody models. The Python `IRPActivityDiagram` shall extend
`IRPStatechartDiagram`, register itself for the meta class `"ActivityDiagram"`,
and expose both JavaDoc-owned members through the pywin32 contract.

`get_flowchart` returns the wrapped `IRPFlowchart` underlying the diagram
through the pywin32-exposed `getFlowchart` method. `decompose_swimlane` is
present in JavaDoc but absent from the registered pywin32 interface, so it is
preserved as a Java-signature `NotImplementedError` stub and recorded in
`documented_unavailable`.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_activity_diagram.py`;
the class was split out of the shared `irp_diagram_types.py` module in its own
sync run and its registration replaced the previous `"ActivityDiagram"` →
`IRPDiagram` mapping. Unit tests in the mirrored unit path use only fake COM
objects and give 100% statement/branch coverage of the wrapper. Integration
tests in the mirrored integration path create real activity diagrams from a
flowchart and assert the stub raises before dispatch.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_activity_diagram.py:IRPActivityDiagram
**Last Changed:** 2026-11-30
