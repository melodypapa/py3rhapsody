# Rhapsody API Validation: IRPConnector

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPConnector` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_connector.py`)
- Members: Python `16`, Java `16`, pywin32 `16`
- Deviation items: `0` (actionable `0`, expected binding differences `0`, wrapper backlog `0`)
- Resolved stubs (not counted as deviations): `0` (JavaDoc member implemented as a NotImplementedError stub; `UNAVAILABLE_DOCUMENTED` or `JAVA_API_NOT_IMPLEMENTED`)
- Status legend: `MATCH` verified binding · `UNAVAILABLE_DOCUMENTED` pywin32 lacks the member (NotImplementedError stub) · `JAVA_API_NOT_IMPLEMENTED` Java API reports 'Not implemented' (NotImplementedError stub) · `ALIAS_DOCUMENTED` documented alias · actionable rows are named by code in `Comparison details`

## Comparison details

| Python model wrapper | Java API | pywin32 | Comparison status | Recommended change |
| --- | --- | --- | --- | --- |

## Expected Binding Differences

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

## Resolved Stubs (not deviations)

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

## Wrapper Backlog

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

<details>
<summary>Correct items (14) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| connector_type (property) -> connectorType | getConnectorType (method) | connectorType (property) | MATCH | — |
| create_default_transition() -> createDefaultTransition | createDefaultTransition (method) | createDefaultTransition (method) | MATCH | — |
| get_derived_in_edges() -> getDerivedInEdges | getDerivedInEdges (method) | getDerivedInEdges (method) | MATCH | — |
| get_derived_out_edge() -> getDerivedOutEdge | getDerivedOutEdge (method) | getDerivedOutEdge (method) | MATCH | — |
| get_its_swimlane() -> getItsSwimlane; set_its_swimlane() -> setItsSwimlane | getItsSwimlane (method); setItsSwimlane (method) | getItsSwimlane (method); setItsSwimlane (method) | MATCH | — |
| get_of_state() -> getOfState; set_of_state() -> setOfState | getOfState (method); setOfState (method) | getOfState (method); setOfState (method) | MATCH | — |
| is_condition_connector() -> isConditionConnector | isConditionConnector (method) | isConditionConnector (method) | MATCH | — |
| is_diagram_connector() -> isDiagramConnector | isDiagramConnector (method) | isDiagramConnector (method) | MATCH | — |
| is_fork_connector() -> isForkConnector | isForkConnector (method) | isForkConnector (method) | MATCH | — |
| is_history_connector() -> isHistoryConnector | isHistoryConnector (method) | isHistoryConnector (method) | MATCH | — |
| is_join_connector() -> isJoinConnector | isJoinConnector (method) | isJoinConnector (method) | MATCH | — |
| is_junction_connector() -> isJunctionConnector | isJunctionConnector (method) | isJunctionConnector (method) | MATCH | — |
| is_stub_connector() -> isStubConnector | isStubConnector (method) | isStubConnector (method) | MATCH | — |
| is_termination_connector() -> isTerminationConnector | isTerminationConnector (method) | isTerminationConnector (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
