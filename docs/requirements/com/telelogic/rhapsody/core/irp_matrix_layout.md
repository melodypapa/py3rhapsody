## SWR_ELEM_00368: IRPMatrixLayout Wrapper

**ID:** SWR_ELEM_00368
**Title:** IRPMatrixLayout wraps the element-type layout of a matrix view
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPMatrixLayout` interface describes the element types shown in the cells, "from" rows, and "to" columns of a matrix view, plus the optional table-layout query used for either axis. pywin32 exposes the accessors as COM methods with a capital `Get` / `Set` prefix, so the wrapper calls those exact members while exposing the JavaDoc-derived snake_case Python methods and registers for the meta class `"MatrixLayout"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_matrix_layout.py:IRPMatrixLayout` (canonical package; canonical module).
**Last Changed:** 2026-11-29
