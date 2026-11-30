# Rhapsody API Validation: IRPMatrixView

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPMatrixView` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_matrix_view.py`)
- Members: Python `17`, Java `19`, pywin32 `13`
- Deviation items: `0` (actionable `0`, expected binding differences `0`, wrapper backlog `0`)
- Resolved stubs (not counted as deviations): `5` (JavaDoc member implemented as a NotImplementedError stub; `UNAVAILABLE_DOCUMENTED` or `JAVA_API_NOT_IMPLEMENTED`)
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
| get_cell_elements() (no static COM member) | getCellElements (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| get_cell_string() (no static COM member) | getCellString (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| get_column_count() (no static COM member) | getColumnCount (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| get_row_count() (no static COM member) | getRowCount (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| update_view_on_server() (no static COM member) | updateViewOnServer (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |

## Wrapper Backlog

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

<details>
<summary>Correct items (9) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| get_content() -> GetContent | getContent (method) | GetContent (method) | MATCH | — |
| get_from_scope() -> GetFromScope; set_from_scope() -> SetFromScope | getFromScope (method); setFromScope (method) | GetFromScope (method); SetFromScope (method) | MATCH | — |
| get_html_content() -> GetHTMLContent | getHTMLContent (method) | GetHTMLContent (method) | MATCH | — |
| get_image_collection() -> GetImageCollection | getImageCollection (method) | GetImageCollection (method) | MATCH | — |
| get_its_matrix_layout() -> GetItsMatrixLayout; set_its_matrix_layout() -> SetItsMatrixLayout | getItsMatrixLayout (method); setItsMatrixLayout (method) | GetItsMatrixLayout (method); SetItsMatrixLayout (method); setItsMatrixLayout (method) | MATCH | — |
| get_to_scope() -> GetToScope; set_to_scope() -> SetToScope | getToScope (method); setToScope (method) | GetToScope (method); SetToScope (method) | MATCH | — |
| include_descendants_from_scope (property) -> includeDescendantsFromScope | getIncludeDescendantsFromScope (method); setIncludeDescendantsFromScope (method) | includeDescendantsFromScope (property) | MATCH | — |
| include_descendants_to_scope (property) -> includeDescendantsToScope | getIncludeDescendantsToScope (method); setIncludeDescendantsToScope (method) | includeDescendantsToScope (property) | MATCH | — |
| open() -> open | open (method) | open (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
