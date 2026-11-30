# Rhapsody API Validation: IRPMatrixLayout

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPMatrixLayout` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_matrix_layout.py`)
- Members: Python `14`, Java `14`, pywin32 `16`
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
| get_cell_element_types() -> GetCellElementTypes; set_cell_element_types() -> SetCellElementTypes | getCellElementTypes (method); setCellElementTypes (method) | GetCellElementTypes (method); SetCellElementTypes (method) | MATCH | — |
| get_from_element_types() -> GetFromElementTypes; set_from_element_types() -> SetFromElementTypes | getFromElementTypes (method); setFromElementTypes (method) | GetFromElementTypes (method); SetFromElementTypes (method) | MATCH | — |
| get_from_element_types_query_to_use() -> GetFromElementTypesQueryToUse; set_from_element_types_query_to_use() -> SetFromElementTypesQueryToUse | getFromElementTypesQueryToUse (method); setFromElementTypesQueryToUse (method) | GetFromElementTypesQueryToUse (method); SetFromElementTypesQueryToUse (method); setFromElementTypesQueryToUse (method) | MATCH | — |
| get_from_element_types_use_query_or_elements_list() -> GetFromElementTypesUseQueryOrElementsList; set_from_element_types_use_query_or_elements_list() -> SetFromElementTypesUseQueryOrElementsList | getFromElementTypesUseQueryOrElementsList (method); setFromElementTypesUseQueryOrElementsList (method) | GetFromElementTypesUseQueryOrElementsList (method); SetFromElementTypesUseQueryOrElementsList (method) | MATCH | — |
| get_to_element_types() -> GetToElementTypes; set_to_element_types() -> SetToElementTypes | getToElementTypes (method); setToElementTypes (method) | GetToElementTypes (method); SetToElementTypes (method) | MATCH | — |
| get_to_element_types_query_to_use() -> GetToElementTypesQueryToUse; set_to_element_types_query_to_use() -> SetToElementTypesQueryToUse | getToElementTypesQueryToUse (method); setToElementTypesQueryToUse (method) | GetToElementTypesQueryToUse (method); SetToElementTypesQueryToUse (method); setToElementTypesQueryToUse (method) | MATCH | — |
| get_to_element_types_use_query_or_elements_list() -> GetToElementTypesUseQueryOrElementsList; set_to_element_types_use_query_or_elements_list() -> SetToElementTypesUseQueryOrElementsList | getToElementTypesUseQueryOrElementsList (method); setToElementTypesUseQueryOrElementsList (method) | GetToElementTypesUseQueryOrElementsList (method); SetToElementTypesUseQueryOrElementsList (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
