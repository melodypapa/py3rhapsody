## SWR_ELEM_00405: IRPExternalCheckRegistry Wrapper

**ID:** SWR_ELEM_00405
**Title:** IRPExternalCheckRegistry wraps external check callbacks
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPExternalCheckRegistry` interface exposes failed-element comment
callbacks. pywin32 exposes them as methods plus a read-only `interfaceName`
property.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_external_check_registry.py:IRPExternalCheckRegistry` (canonical package).
**Last Changed:** 2026-11-30
