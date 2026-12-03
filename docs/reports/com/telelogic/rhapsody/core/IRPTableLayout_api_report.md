# Rhapsody API Validation: IRPTableLayout

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPTableLayout` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_table_layout.py`)
- Members: Python `50`, Java `50`, pywin32 `53`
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
<summary>Correct items (28) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_column() -> AddColumn | addColumn (method) | AddColumn (method) | MATCH | — |
| add_column_ex() -> AddColumnEx | addColumnEx (method) | AddColumnEx (method) | MATCH | — |
| column_count (property) -> ColumnCount | getColumnCount (method) | ColumnCount (property) | MATCH | — |
| get_collapse_first_column() -> GetCollapseFirstColumn; set_collapse_first_column() -> SetCollapseFirstColumn | getCollapseFirstColumn (method); setCollapseFirstColumn (method) | GetCollapseFirstColumn (method); SetCollapseFirstColumn (method) | MATCH | — |
| get_column_context() -> GetColumnContext; set_column_context() -> SetColumnContext | getColumnContext (method); setColumnContext (method) | GetColumnContext (method); SetColumnContext (method) | MATCH | — |
| get_column_default_width() -> GetColumnDefaultWidth; set_column_default_width() -> SetColumnDefaultWidth | getColumnDefaultWidth (method); setColumnDefaultWidth (method) | GetColumnDefaultWidth (method); SetColumnDefaultWidth (method) | MATCH | — |
| get_column_implementation_allow_new() -> GetColumnImplementationAllowNew; set_column_implementation_allow_new() -> SetColumnImplementationAllowNew | getColumnImplementationAllowNew (method); setColumnImplementationAllowNew (method) | GetColumnImplementationAllowNew (method); SetColumnImplementationAllowNew (method) | MATCH | — |
| get_column_implementation_allow_select() -> GetColumnImplementationAllowSelect; set_column_implementation_allow_select() -> SetColumnImplementationAllowSelect | getColumnImplementationAllowSelect (method); setColumnImplementationAllowSelect (method) | GetColumnImplementationAllowSelect (method); SetColumnImplementationAllowSelect (method) | MATCH | — |
| get_column_implementation_cell_type() -> GetColumnImplementationCellType; set_column_implementation_cell_type() -> SetColumnImplementationCellType | getColumnImplementationCellType (method); setColumnImplementationCellType (method) | GetColumnImplementationCellType (method); SetColumnImplementationCellType (method) | MATCH | — |
| get_column_implementation_display_property() -> GetColumnImplementationDisplayProperty; set_column_implementation_display_property() -> SetColumnImplementationDisplayProperty | getColumnImplementationDisplayProperty (method); setColumnImplementationDisplayProperty (method) | GetColumnImplementationDisplayProperty (method); SetColumnImplementationDisplayProperty (method) | MATCH | — |
| get_column_implementation_getter_code() -> GetColumnImplementationGetterCode; set_column_implementation_getter_code() -> SetColumnImplementationGetterCode | getColumnImplementationGetterCode (method); setColumnImplementationGetterCode (method) | GetColumnImplementationGetterCode (method); SetColumnImplementationGetterCode (method) | MATCH | — |
| get_column_implementation_imports() -> GetColumnImplementationImports; set_column_implementation_imports() -> SetColumnImplementationImports | getColumnImplementationImports (method); setColumnImplementationImports (method) | GetColumnImplementationImports (method); SetColumnImplementationImports (method) | MATCH | — |
| get_column_implementation_picker_code() -> GetColumnImplementationPickerCode; set_column_implementation_picker_code() -> SetColumnImplementationPickerCode | getColumnImplementationPickerCode (method); setColumnImplementationPickerCode (method) | GetColumnImplementationPickerCode (method); SetColumnImplementationPickerCode (method) | MATCH | — |
| get_column_implementation_setter_code() -> GetColumnImplementationSetterCode; set_column_implementation_setter_code() -> SetColumnImplementationSetterCode | getColumnImplementationSetterCode (method); setColumnImplementationSetterCode (method) | GetColumnImplementationSetterCode (method); SetColumnImplementationSetterCode (method) | MATCH | — |
| get_column_name() -> GetColumnName; set_column_name() -> SetColumnName | getColumnName (method); setColumnName (method) | GetColumnName (method); SetColumnName (method) | MATCH | — |
| get_column_property() -> GetColumnProperty; set_column_property() -> SetColumnProperty | getColumnProperty (method); setColumnProperty (method) | GetColumnProperty (method); SetColumnProperty (method) | MATCH | — |
| get_column_type() -> GetColumnType; set_column_type() -> SetColumnType | getColumnType (method); setColumnType (method) | GetColumnType (method); SetColumnType (method) | MATCH | — |
| get_columns() -> GetColumns | getColumns (method) | GetColumns (method) | MATCH | — |
| get_element_types() -> GetElementTypes; set_element_types() -> SetElementTypes | getElementTypes (method); setElementTypes (method) | GetElementTypes (method); SetElementTypes (method) | MATCH | — |
| get_from_element_types() -> GetFromElementTypes; set_from_element_types() -> SetFromElementTypes | getFromElementTypes (method); setFromElementTypes (method) | GetFromElementTypes (method); SetFromElementTypes (method) | MATCH | — |
| get_from_element_types_query_to_use() -> GetFromElementTypesQueryToUse; set_from_element_types_query_to_use() -> SetFromElementTypesQueryToUse | getFromElementTypesQueryToUse (method); setFromElementTypesQueryToUse (method) | GetFromElementTypesQueryToUse (method); SetFromElementTypesQueryToUse (method); setFromElementTypesQueryToUse (method) | MATCH | — |
| get_from_element_types_use_query_or_elements_list() -> GetFromElementTypesUseQueryOrElementsList; set_from_element_types_use_query_or_elements_list() -> SetFromElementTypesUseQueryOrElementsList | getFromElementTypesUseQueryOrElementsList (method); setFromElementTypesUseQueryOrElementsList (method) | GetFromElementTypesUseQueryOrElementsList (method); SetFromElementTypesUseQueryOrElementsList (method) | MATCH | — |
| get_relation_table() -> GetRelationTable; set_relation_table() -> SetRelationTable | getRelationTable (method); setRelationTable (method) | GetRelationTable (method); SetRelationTable (method) | MATCH | — |
| get_result_list() -> GetResultList | getResultList (method) | GetResultList (method); getResultList (method) | MATCH | — |
| get_to_element_types() -> GetToElementTypes; set_to_element_types() -> SetToElementTypes | getToElementTypes (method); setToElementTypes (method) | GetToElementTypes (method); SetToElementTypes (method) | MATCH | — |
| get_to_element_types_query_to_use() -> GetToElementTypesQueryToUse; set_to_element_types_query_to_use() -> SetToElementTypesQueryToUse | getToElementTypesQueryToUse (method); setToElementTypesQueryToUse (method) | GetToElementTypesQueryToUse (method); SetToElementTypesQueryToUse (method); setToElementTypesQueryToUse (method) | MATCH | — |
| get_to_element_types_use_query_or_elements_list() -> GetToElementTypesUseQueryOrElementsList; set_to_element_types_use_query_or_elements_list() -> SetToElementTypesUseQueryOrElementsList | getToElementTypesUseQueryOrElementsList (method); setToElementTypesUseQueryOrElementsList (method) | GetToElementTypesUseQueryOrElementsList (method); SetToElementTypesUseQueryOrElementsList (method) | MATCH | — |
| remove_column() -> RemoveColumn | removeColumn (method) | RemoveColumn (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
