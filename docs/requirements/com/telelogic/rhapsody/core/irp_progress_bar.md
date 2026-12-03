## SWR_ELEM_00408: IRPProgressBar Wrapper

**ID:** SWR_ELEM_00408
**Title:** IRPProgressBar wraps a codegen progress bar
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPProgressBar` interface exposes reset, tick, and many optional
UI properties. pywin32 exposes only `interfaceName`, `reset`, and `tick`; the
other JavaDoc members are documented Java-only differences. `tick` is a
documented alias for the JavaDoc `getTick` name.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_progress_bar.py:IRPProgressBar` (canonical package).
**Last Changed:** 2026-11-30
