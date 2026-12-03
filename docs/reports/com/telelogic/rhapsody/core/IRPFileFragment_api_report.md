# Rhapsody API Validation: IRPFileFragment

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPFileFragment` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_file_fragment.py`)
- Members: Python `4`, Java `5`, pywin32 `4`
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
| fragment_element (property) -> fragmentElement | getFragmentElement (method) | fragmentElement (property) | MATCH | — |
| fragment_text (property) -> fragmentText | getFragmentText (method); setFragmentText (method) | fragmentText (property) | MATCH | — |
| fragment_type (property) -> fragmentType | getFragmentType (method) | fragmentType (property) | MATCH | — |
| move_fragment_in_owner() -> moveFragmentInOwner | moveFragmentInOwner (method) | moveFragmentInOwner (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
