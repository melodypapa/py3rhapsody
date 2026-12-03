## SWR_ELEM_00412: IRPBaseExternalCodeGeneratorTool Wrapper

**ID:** SWR_ELEM_00412
**Title:** IRPBaseExternalCodeGeneratorTool wraps codegen callbacks
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPBaseExternalCodeGeneratorTool` interface exposes progress and
message callbacks used by external code generators. pywin32 exposes all three
members as methods. No live fixture exists for this abstract base.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_base_external_code_generator_tool.py:IRPBaseExternalCodeGeneratorTool` (canonical package).
**Last Changed:** 2026-11-30
