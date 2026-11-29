## SWR_ELEM_00365: IRPConnector Wrapper

**ID:** SWR_ELEM_00365
**Title:** IRPConnector wraps statechart connector elements
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPConnector` interface represents a statechart connector (condition, history, join, fork, junction, termination, and pin connectors) and extends `IRPStateVertex`. The wrapper owns sixteen JavaDoc members: the read-only `connectorType` property (Python `connector_type`) plus fifteen methods covering default-transition creation, derived in/out edges, swimlane and owning-state access, and the eight connector-type predicates. Every method parameter follows the documented COM object type. The wrapper registers for the meta class `"Connector"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_connector.py:IRPConnector` (canonical package; canonical module).
**Last Changed:** 2026-11-29
