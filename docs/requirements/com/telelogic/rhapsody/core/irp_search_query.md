## SWR_ELEM_00396: IRPSearchQuery Wrapper

**ID:** SWR_ELEM_00396
**Title:** IRPSearchQuery wraps Rhapsody search criteria
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPSearchQuery` interface describes the search criteria objects used
by `IRPSearchManager` to carry out searches. pywin32 exposes most accessors as
capital-prefixed COM methods (`AddFilterElementType`, `GetFilterElementTypes`,
...) and the filter/scalar accessors as COM properties (`filterUnitsOnly`,
`matchCase`, `searchText`, ...), so the Python surface mirrors those exact
shapes. Capital spellings are bound where catalog lists both a capital and a
lowercase twin, because the live surface exposes only the capital variants.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_search_query.py:IRPSearchQuery` (canonical package).
**Last Changed:** 2026-11-30
