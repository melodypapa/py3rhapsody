# Rhapsody API Validation: IRPFile

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPFile` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_file.py`)
- Members: Python `14`, Java `15`, pywin32 `14`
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
<summary>Correct items (13) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_element() -> addElement | addElement (method) | addElement (method) | MATCH | — |
| add_model_element() -> addModelElement | addModelElement (method) | addModelElement (method) | MATCH | — |
| add_package_to_scope() -> addPackageToScope | addPackageToScope (method) | addPackageToScope (method) | MATCH | — |
| add_text_element() -> addTextElement | addTextElement (method) | addTextElement (method) | MATCH | — |
| add_to_scope() -> addToScope | addToScope (method) | addToScope (method) | MATCH | — |
| elements (property) -> elements | getElements (method) | elements (property) | MATCH | — |
| file_fragments (property) -> fileFragments | getFileFragments (method) | fileFragments (property) | MATCH | — |
| file_type (property) -> fileType | getFileType (method); setFileType (method) | fileType (property) | MATCH | — |
| files (property) -> files | getFiles (method) | files (property) | MATCH | — |
| get_imp_name() -> getImpName | getImpName (method) | getImpName (method) | MATCH | — |
| get_path() -> path; set_path() -> setPath | getPath (method); setPath (method) | path (method); setPath (method) | MATCH | — |
| get_spec_name() -> getSpecName | getSpecName (method) | getSpecName (method) | MATCH | — |
| is_empty() -> isEmpty | isEmpty (method) | isEmpty (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
