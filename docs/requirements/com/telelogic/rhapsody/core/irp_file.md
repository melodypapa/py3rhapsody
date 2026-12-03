## SWR_ELEM_00397: IRPFile Wrapper

**ID:** SWR_ELEM_00397
**Title:** IRPFile wraps a generated file or folder
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPFile` interface represents a file or folder generated during
code generation. pywin32 exposes the collection/scalar accessors as COM
properties (`elements`, `fileFragments`, `fileType`, `files`) and `path` as a
method, so the Python surface mirrors those shapes. The setter for `fileType`
is retained even though live writes fault on this build.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_file.py:IRPFile` (canonical package).
**Last Changed:** 2026-11-30
