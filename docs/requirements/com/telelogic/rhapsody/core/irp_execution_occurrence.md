## SWR_ELEM_00381: IRPExecutionOccurrence Wrapper

**ID:** SWR_ELEM_00381
**Title:** IRPExecutionOccurrence wraps a message execution occurrence
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPExecutionOccurrence` interface represents the execution occurrence of a message in a sequence diagram. pywin32 exposes `getMessage` as the COM property `message`, so the wrapper surfaces `message` as a read-only Python property returning `IRPMessage` (or None). The wrapper registers for the meta class `"ExecutionOccurrence"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_execution_occurrence.py:IRPExecutionOccurrence` (canonical package; canonical module).
**Last Changed:** 2026-11-29
