# Rhapsody API Validation: IRPStateVertex

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPStateVertex` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_state_vertex.py`)
- Members: Python `6`, Java `7`, pywin32 `6`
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
<summary>Correct items (6) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_flow() -> addFlow | addFlow (method) | addFlow (method) | MATCH | — |
| add_transition() -> addTransition | addTransition (method) | addTransition (method) | MATCH | — |
| delete_transition() -> deleteTransition | deleteTransition (method) | deleteTransition (method) | MATCH | — |
| get_in_transitions() -> getInTransitions | getInTransitions (method) | getInTransitions (method) | MATCH | — |
| get_out_transitions() -> getOutTransitions | getOutTransitions (method) | getOutTransitions (method) | MATCH | — |
| parent (property) -> parent | getParent (method); setParent (method) | parent (property) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
