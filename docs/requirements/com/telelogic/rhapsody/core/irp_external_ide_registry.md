## SWR_ELEM_00403: IRPExternalIDERegistry Wrapper

**ID:** SWR_ELEM_00403
**Title:** IRPExternalIDERegistry wraps external IDE integration callbacks
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPExternalIDERegistry` interface exposes progress callbacks and
IDE text messages. pywin32 exposes the callbacks as capital-prefixed COM methods
and `interfaceName` as a property. No live fixture exists because the
application accessor returns a wrapper with a null COM object.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_external_ide_registry.py:IRPExternalIDERegistry` (canonical package).
**Last Changed:** 2026-11-30
