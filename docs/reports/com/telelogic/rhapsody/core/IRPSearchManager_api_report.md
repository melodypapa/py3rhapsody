# Rhapsody API Validation: IRPSearchManager

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPSearchManager` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_search_manager.py`)
- Members: Python `5`, Java `5`, pywin32 `8`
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
| create_search_query() -> CreateSearchQuery | createSearchQuery (method) | CreateSearchQuery (method) | MATCH | — |
| interface_name (property) -> interfaceName | getInterfaceName (method) | interfaceName (property) | MATCH | — |
| search() -> Search | search (method) | Search (method); search (method) | MATCH | — |
| search_and_show_results() -> SearchAndShowResults | searchAndShowResults (method) | SearchAndShowResults (method); searchAndShowResults (method) | MATCH | — |
| search_async() -> SearchAsync | searchAsync (method) | SearchAsync (method); searchAsync (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
