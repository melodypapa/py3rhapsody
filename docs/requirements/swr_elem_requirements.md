# Software Requirements - ELEM (Model Element Wrappers)

**Category:** ELEM
**Prefix:** SWR
**Source:** Extracted from code
**Last Validated:** 2026-07-07

---

## SWR_ELEM_00013: Element Module Registration on Import

**ID:** SWR_ELEM_00013
**Title:** Importing rhapsody_cli.models.elements registers all core element wrappers
**Status:** Implemented
**Priority:** High
**Description:**
The `rhapsody_cli.models.elements` package `__init__.py` shall import the family
wrapper modules (`classifiers`, `containment`, `diagrams`, `relations`,
`requirements`, `variables`). Those modules shall call `register_wrapper` at import
time so that, after importing the package, the `wrap()` factory is populated for all
core element types. Legacy one-class modules may re-export wrappers for backward
compatibility, but they shall not change registry contents.
**Implementation:** src/rhapsody_cli/models/elements/__init__.py
**Last Changed:** 2026-07-07
