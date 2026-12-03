## SWR_ELEM_00387: IRPStatechartDiagram Wrapper

**ID:** SWR_ELEM_00387
**Title:** IRPStatechartDiagram wraps statechart diagrams in a Rhapsody model
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPStatechartDiagram` JavaDoc interface represents statecharts in a Rhapsody
model. The Python `IRPStatechartDiagram` shall extend `IRPDiagram`, register
itself for the meta class `"StatechartDiagram"`, and expose all three
JavaDoc-owned members through the pywin32 contract.

`add_and_line` forwards to `addAndLine(sourceState, xStartPosition,
yStartPosition, xEndPosition, yEndPosition)` and passes each JavaDoc coordinate
once — the duplicate `yEndPosition` argument in the legacy implementation is
corrected. `create_graphics` forwards to `createGraphics`; `get_statechart`
forwards to `getStatechart` and returns the wrapped `IRPStatechart`.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_statechart_diagram.py`;
the class was split out of the shared `irp_diagram_types.py` module in its own
sync run. Unit tests in the mirrored unit path use only fake COM objects and
give 100% statement/branch coverage of the wrapper. Integration tests in the
mirrored integration path create real statecharts and exercise the three
members.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_statechart_diagram.py:IRPStatechartDiagram
**Last Changed:** 2026-11-30
