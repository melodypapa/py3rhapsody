# Rhapsody API Validation: IRPRhapsodyServer

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPRhapsodyServer` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_rhapsody_server.py`)
- Members: Python `5`, Java `5`, pywin32 `5`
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
| get_application() -> getApplication | getApplication (method) | getApplication (method) | MATCH | — |
| get_hidden_application() -> getHiddenApplication | getHiddenApplication (method) | getHiddenApplication (method) | MATCH | — |
| get_uninitialized_application() -> getUninitializedApplication | getUninitializedApplication (method) | getUninitializedApplication (method) | MATCH | — |
| initialize_application() -> initializeApplication | initializeApplication (method) | initializeApplication (method) | MATCH | — |
| interface_name (property) -> interfaceName | getInterfaceName (method) | interfaceName (property) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
