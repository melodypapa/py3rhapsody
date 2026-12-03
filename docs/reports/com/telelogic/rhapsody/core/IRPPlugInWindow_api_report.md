# Rhapsody API Validation: IRPPlugInWindow

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPPlugInWindow` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_plug_in_window.py`)
- Members: Python `9`, Java `9`, pywin32 `9`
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
<summary>Correct items (7) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| destroy_window() -> DestroyWindow | destroyWindow (method) | DestroyWindow (method) | MATCH | — |
| get_docking() -> GetDocking; set_docking() -> SetDocking | getDocking (method); setDocking (method) | GetDocking (method); SetDocking (method) | MATCH | — |
| get_pos_string() -> GetPosString; set_pos_string() -> SetPosString | getPosString (method); setPosString (method) | GetPosString (method); SetPosString (method) | MATCH | — |
| get_window_handle() -> GetWindowHandle | getWindowHandle (method) | GetWindowHandle (method) | MATCH | — |
| interface_name (property) -> interfaceName | getInterfaceName (method) | interfaceName (property) | MATCH | — |
| set_title() -> SetTitle | setTitle (method) | SetTitle (method) | MATCH | — |
| show_window() -> ShowWindow | showWindow (method) | ShowWindow (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
