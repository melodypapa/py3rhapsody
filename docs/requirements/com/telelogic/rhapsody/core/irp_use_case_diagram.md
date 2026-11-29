## SWR_ELEM_00390: IRPUseCaseDiagram Wrapper

**ID:** SWR_ELEM_00390
**Title:** IRPUseCaseDiagram wraps use case diagrams in a Rhapsody model
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPUseCaseDiagram` JavaDoc interface represents use case diagrams in a
Rhapsody model. The interface owns no members; all behavior is inherited from
`IRPDiagram`, `IRPModelElement`, and `IRPUnit`. The Python
`IRPUseCaseDiagram` shall extend `IRPDiagram` and register itself for the meta
class `"UseCaseDiagram"`.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_use_case_diagram.py`;
the class was split out of the shared `irp_diagram_types.py` module in its own
sync run. Unit tests in the mirrored unit path use only fake COM objects and
give 100% statement/branch coverage of the wrapper. The integration test
verifies that `IRPPackage.add_use_case_diagram` returns the registered wrapper.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_use_case_diagram.py:IRPUseCaseDiagram
**Last Changed:** 2026-11-30
