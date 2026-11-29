## SWR_ELEM_00369: IRPTableView Wrapper

**ID:** SWR_ELEM_00369
**Title:** IRPTableView wraps a Rhapsody table view over a table layout
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPTableView` interface describes a table view: its table layout, scope, include-descendants setting, exported content, and rendered images. pywin32 exposes the content, HTML, image, layout, and scope accessors as capital-prefixed COM methods and the include-descendants pair as the read/write `includeDescendants` property; the wrapper follows those exact shapes. Seven JavaDoc members (`getCellElements`, `getCellString`, `getColumnCount`, `getRowCount`, `updateViewOnServer`, `getUseOwnerScope`, `setUseOwnerScope`) are absent from the pywin32 catalog and raise `NotImplementedError` before any COM dispatch. The wrapper registers for the meta class `"TableView"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_table_view.py:IRPTableView` (canonical package; canonical module).
**Last Changed:** 2026-11-29
