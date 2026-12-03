# Rhapsody API Validation: IRPExternalIDERegistry

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPExternalIDERegistry` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_external_ide_registry.py`)
- Members: Python `4`, Java `4`, pywin32 `5`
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
<summary>Correct items (4) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| interface_name (property) -> interfaceName | getInterfaceName (method) | interfaceName (property) | MATCH | — |
| progress_task_asynch_callback() -> ProgressTaskAsynchCallback | progressTaskAsynchCallback (method) | ProgressTaskAsynchCallback (method) | MATCH | — |
| progress_task_asynch_eliminate() -> ProgressTaskAsynchEliminate | progressTaskAsynchEliminate (method) | ProgressTaskAsynchEliminate (method) | MATCH | — |
| send_ide_text_message() -> sendIDETextMessage | sendIDETextMessage (method) | SendIDETextMessage (method); sendIDETextMessage (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
