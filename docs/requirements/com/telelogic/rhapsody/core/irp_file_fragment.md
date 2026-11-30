## SWR_ELEM_00404: IRPFileFragment Wrapper

**ID:** SWR_ELEM_00404
**Title:** IRPFileFragment wraps a generated file fragment
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPFileFragment` interface exposes a fragment's element, text,
type, and an operation to move it within its owner. pywin32 exposes the three
accessors as COM properties and the move operation as a method.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_file_fragment.py:IRPFileFragment` (canonical package).
**Last Changed:** 2026-11-30
