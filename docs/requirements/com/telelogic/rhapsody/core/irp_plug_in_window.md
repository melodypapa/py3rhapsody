## SWR_ELEM_00400: IRPPlugInWindow Wrapper

**ID:** SWR_ELEM_00400
**Title:** IRPPlugInWindow wraps an IDE plug-in window
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPPlugInWindow` interface exposes window state (docking, position,
title, handle) and show/destroy operations. pywin32 exposes these as
capital-prefixed COM methods plus a read-only `interfaceName` property. Two
setters execute without error but do not persist live values on this build.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_plug_in_window.py:IRPPlugInWindow` (canonical package).
**Last Changed:** 2026-11-30
