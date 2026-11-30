## SWR_ELEM_00425: IRPInternalOEMPlugin Wrapper

**ID:** SWR_ELEM_00425
**Title:** IRPInternalOEMPlugin wraps plugin lifecycle callbacks with capital COM spellings
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPInternalOEMPlugin` interface exposes the lifecycle callbacks that Rhapsody invokes on an internal OEM plugin. The Python `IRPInternalOEMPlugin` shall extend `IRPModelElement` and expose its fourteen JavaDoc-owned members with snake_case names. The registered pywin32 interface exposes the callbacks only under capital spellings (`ActiveProjectAboutToChange`, `RhpPluginInit`, `RhpPluginSetApplication`, and so on), so every binding shall call exactly that catalogued member through `call_com`; the legacy lowercase spellings are not exposed and shall not be probed. No Python member is property-shaped.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_internal_oem_plugin.py:IRPInternalOEMPlugin` (split out of `irp_ide.py`; canonical package move completed; thirteen lowercase bindings migrated to the catalogued capital members; no live fixture exists for integration execution).
**Last Changed:** 2026-11-30
