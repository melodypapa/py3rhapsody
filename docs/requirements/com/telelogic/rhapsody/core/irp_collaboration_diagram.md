## SWR_ELEM_00389: IRPCollaborationDiagram Wrapper

**ID:** SWR_ELEM_00389
**Title:** IRPCollaborationDiagram wraps collaboration diagrams in a Rhapsody model
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPCollaborationDiagram` JavaDoc interface represents collaboration
diagrams in a Rhapsody model. The Python `IRPCollaborationDiagram` shall extend
`IRPDiagram`, register itself for the meta class `"CollaborationDiagram"`, and
expose its single JavaDoc-owned member through the pywin32 contract.

`get_logical_collaboration` forwards to the catalog method
`getLogicalCollaboration` and returns the wrapped `IRPCollaboration`. The
canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_collaboration_diagram.py`;
the class was split out of the shared `irp_diagram_types.py` module in its own
sync run. Unit tests in the mirrored unit path use only fake COM objects and
give 100% statement/branch coverage of the wrapper. Integration tests in the
mirrored integration path create a real collaboration diagram and assert the
retrieved collaboration is stable across calls.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_collaboration_diagram.py:IRPCollaborationDiagram
**Last Changed:** 2026-11-30
