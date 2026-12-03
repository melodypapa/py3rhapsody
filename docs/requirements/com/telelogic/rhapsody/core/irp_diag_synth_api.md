## SWR_ELEM_00399: IRPDiagSynthAPI Wrapper

**ID:** SWR_ELEM_00399
**Title:** IRPDiagSynthAPI wraps diagram synthesis operations
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPDiagSynthAPI` interface provides sequence-diagram synthesis
operations. pywin32 exposes most accessors as capital-prefixed COM methods
(`AddInstance`, `CreateSD2`, `SDAddConditionMark`, `SendMessage`, ...) and
`interfaceName` as a property. No live fixture exists because
`IRPApplication.getDiagSynthAPI` is documented "for internal use" and faults
for every client name.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_diag_synth_api.py:IRPDiagSynthAPI` (canonical package).
**Last Changed:** 2026-11-30
