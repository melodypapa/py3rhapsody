## SWR_ELEM_00407: IRPSearchResult Wrapper

**ID:** SWR_ELEM_00407
**Title:** IRPSearchResult wraps a model search result
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPSearchResult` interface exposes a matched model object and its
field data. pywin32 exposes all four accessors as COM properties, mirrored by
the Python surface. No reliable live result fixture exists on this build.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_search_result.py:IRPSearchResult` (canonical package).
**Last Changed:** 2026-11-30
