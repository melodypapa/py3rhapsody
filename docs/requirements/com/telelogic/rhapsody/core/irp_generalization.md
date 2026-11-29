## SWR_ELEM_00063: IRPGeneralization Wrapper

**ID:** SWR_ELEM_00063
**Title:** IRPGeneralization wraps a generalization (inheritance) relationship
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPGeneralization` interface represents a generalization relationship and extends `IRPModelElement`. The Python wrapper shall register for the meta class `"Generalization"` and expose `base_class`, `derived_class`, `extension_point`, `is_virtual`, and `visibility` as read/write Python properties backed by the typelib properties `baseClass`, `derivedClass`, `extensionPoint`, `isVirtual`, and `visibility`. Each binding uses exactly one pywin32 member through `get_com_property` / `set_com_property`; the legacy `_get_method_or_property` accessors are removed. JavaDoc describes `getExtensionPoint` / `setExtensionPoint` as a `String`, matching the COM string shape; a fresh generalization returns an empty string. The exact `extensionPoint` setter is retained, but Rhapsody 10.03 rejects every write with COM error `-2147221494` — a recorded live blocker, not a stub.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_generalization.py:IRPGeneralization` (canonical package; property migration; exchange exporter/importer and mirrored tests updated to the property surface).
**Last Changed:** 2026-11-29
