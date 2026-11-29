## SWR_ELEM_00371: IRPMatrixView Wrapper

**ID:** SWR_ELEM_00371
**Title:** IRPMatrixView wraps a Rhapsody matrix view over a matrix layout
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPMatrixView` interface describes a matrix view: its matrix layout, "from" and "to" scopes, include-descendants settings, exported content, and rendered images. pywin32 exposes the content, HTML, image, layout, and scope accessors as capital-prefixed COM methods and the include-descendants pairs as the read/write `includeDescendantsFromScope` / `includeDescendantsToScope` properties; the wrapper follows those exact shapes. Five JavaDoc members (`getCellElements`, `getCellString`, `getColumnCount`, `getRowCount`, `updateViewOnServer`) are absent from the pywin32 catalog and raise `NotImplementedError` before any COM dispatch. The wrapper registers for the meta class `"MatrixView"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_matrix_view.py:IRPMatrixView` (canonical package; canonical module).
**Last Changed:** 2026-11-29
