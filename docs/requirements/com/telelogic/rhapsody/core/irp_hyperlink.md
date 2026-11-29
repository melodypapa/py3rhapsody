## SWR_ELEM_00065: IRPHyperLink Wrapper

**ID:** SWR_ELEM_00065
**Title:** IRPHyperLink wraps a hyperlink dependency between model elements
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPHyperLink` interface represents a hyperlink and extends `IRPDependency`. The Python wrapper shall register for the meta class `"HyperLink"` and expose `url` and `target` as read/write Python properties backed by the typelib `URL` and `target` properties, plus `get_display_option` / `set_display_option` as methods calling the exact pywin32 methods. The legacy `_get_method_or_property` accessors and the unexposed `setURL` direct COM call are removed; JavaDoc's `getURL` / `setURL` map to the writable `URL` property. The three members marked deprecated in the Rhapsody Java API remain intentionally omitted. No live API creates an authentic `HyperLink` element in this environment, so live verification of the wrapper's owned members requires approved skips; exact catalog bindings are retained.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_hyperlink.py:IRPHyperLink` (canonical package; direct pywin32 bindings).
**Last Changed:** 2026-11-29
