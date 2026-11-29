## SWR_ELEM_00395: IRPStructureDiagram Wrapper

**ID:** SWR_ELEM_00395
**Title:** IRPStructureDiagram wraps structure diagrams in a Rhapsody model
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPStructureDiagram` JavaDoc interface represents structure diagrams in a
Rhapsody model. The interface owns no members; all behavior is inherited from
`IRPDiagram`, `IRPModelElement`, and `IRPUnit`. The Python `IRPStructureDiagram`
shall extend `IRPDiagram` and register itself for the meta class
`"StructureDiagram"`.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_structure_diagram.py`;
the class was the last one split out of the shared `irp_diagram_types.py`
aggregate, which is deleted after this run. Unit tests in the mirrored unit path
use only fake COM objects and give 100% statement/branch coverage of the
wrapper. The integration test asserts that the structure diagrams owned by a
newly created class are wrapped by the registered class.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_structure_diagram.py:IRPStructureDiagram
**Last Changed:** 2026-11-30
