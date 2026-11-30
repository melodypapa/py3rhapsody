# Rhapsody API Validation: IRPNode

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPNode` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_node.py`)
- Members: Python `5`, Java `6`, pywin32 `5`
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
<summary>Correct items (5) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_component_instance() -> addComponentInstance | addComponentInstance (method) | addComponentInstance (method) | MATCH | — |
| component_instances (property) -> componentInstances | getComponentInstances (method) | componentInstances (property) | MATCH | — |
| cpu_type (property) -> CPUtype | getCPUtype (method); setCPUtype (method) | CPUtype (property) | MATCH | — |
| delete_component_instance() -> deleteComponentInstance | deleteComponentInstance (method) | deleteComponentInstance (method) | MATCH | — |
| find_component_instance() -> findComponentInstance | findComponentInstance (method) | findComponentInstance (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
