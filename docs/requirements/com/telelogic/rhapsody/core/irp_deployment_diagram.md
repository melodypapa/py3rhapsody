## SWR_ELEM_00392: IRPDeploymentDiagram Wrapper

**ID:** SWR_ELEM_00392
**Title:** IRPDeploymentDiagram wraps deployment diagrams in a Rhapsody model
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPDeploymentDiagram` JavaDoc interface represents deployment diagrams in
Rhapsody models. The interface owns no members; all behavior is inherited from
`IRPDiagram`, `IRPModelElement`, and `IRPUnit`. The Python
`IRPDeploymentDiagram` shall extend `IRPDiagram` and register itself for the
meta class `"DeploymentDiagram"`.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_deployment_diagram.py`;
the class was split out of the shared `irp_diagram_types.py` module in its own
sync run. Unit tests in the mirrored unit path use only fake COM objects and
give 100% statement/branch coverage of the wrapper. The integration test
verifies that `IRPPackage.add_deployment_diagram` returns the registered
wrapper.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_deployment_diagram.py:IRPDeploymentDiagram
**Last Changed:** 2026-11-30
