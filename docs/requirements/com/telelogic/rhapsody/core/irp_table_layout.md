## SWR_ELEM_00373: IRPTableLayout Wrapper

**ID:** SWR_ELEM_00373
**Title:** IRPTableLayout wraps the column layout of a table or matrix view
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPTableLayout` interface describes the column layout shared by table and matrix views: column creation, removal, names, properties, types, default widths, user-defined implementation code, and the "from"/"to" element types and queries used by relation tables. pywin32 exposes the accessors as capital-prefixed COM methods (`GetColumnName`, `SetColumnName`, `AddColumn`, `RemoveColumn`, ...) and `getColumnCount` as the read-only `ColumnCount` COM property, so the wrapper calls those exact members. The `GetResultList` and query setters keep the catalog's lowercase spellings that carry the COM signature metadata. The wrapper registers for the meta class `"TableLayout"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_table_layout.py:IRPTableLayout` (canonical package; canonical module).
**Last Changed:** 2026-11-29
