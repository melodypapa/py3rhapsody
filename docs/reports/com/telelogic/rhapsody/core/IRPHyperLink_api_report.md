# Rhapsody API Validation: IRPHyperLink

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPHyperLink` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_hyperlink.py`)
- Members: Python `4`, Java `8`, pywin32 `4`
- Deviation items: `2` (actionable `0`, expected binding differences `2`, wrapper backlog `0`)
- Resolved stubs (not counted as deviations): `0` (JavaDoc member implemented as a NotImplementedError stub; `UNAVAILABLE_DOCUMENTED` or `JAVA_API_NOT_IMPLEMENTED`)
- Status legend: `MATCH` verified binding · `UNAVAILABLE_DOCUMENTED` pywin32 lacks the member (NotImplementedError stub) · `JAVA_API_NOT_IMPLEMENTED` Java API reports 'Not implemented' (NotImplementedError stub) · `ALIAS_DOCUMENTED` documented alias · actionable rows are named by code in `Comparison details`

## Comparison details

| Python model wrapper | Java API | pywin32 | Comparison status | Recommended change |
| --- | --- | --- | --- | --- |

## Expected Binding Differences

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | getTextToDisplay (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | getTextToDisplayType (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |

## Resolved Stubs (not deviations)

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

## Wrapper Backlog

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

<details>
<summary>Correct items (3) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| get_display_option() -> getDisplayOption; set_display_option() -> setDisplayOption | getDisplayOption (method); setDisplayOption (method) | getDisplayOption (method); setDisplayOption (method) | MATCH | — |
| target (property) -> target | getTarget (method); setTarget (method) | target (property) | MATCH | — |
| url (property) -> URL | getURL (method); setURL (method) | URL (property) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
