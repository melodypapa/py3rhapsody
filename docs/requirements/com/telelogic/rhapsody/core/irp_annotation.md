## SWR_ELEM_00398: IRPAnnotation Wrapper

**ID:** SWR_ELEM_00398
**Title:** IRPAnnotation wraps free-text annotation elements and their anchors
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPAnnotation` interface is the base for free-text annotation elements such as requirements and notes that can be anchored to other model elements. The Python `IRPAnnotation` shall extend `IRPUnit`, register for COM meta class `"Annotation"`, and expose its ten JavaDoc-owned members with snake_case names. The JavaDoc getter/setter pairs for `body`, `specification`, and `specificationRTF` map to the read/write pywin32 properties `body`, `specification`, and `specificationRTF`, exposed as Python properties `body`, `specification`, and `specification_rtf`; the read-only `getAnchoredByMe` maps to the `anchored_by_me` property. `addAnchor`, `removeAnchor`, and `isSpecificationRTF` remain methods bound to their exact catalog members. Every COM binding shall call exactly one catalogued pywin32 member using `call_com` for methods or the COM property helpers for properties.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_annotation.py:IRPAnnotation` (split out of `irp_requirements.py`; canonical package move completed; direct pywin32 members and property shapes verified against the registered typelib).
**Last Changed:** 2026-11-30
