## SWR_ELEM_00367: IRPImageMap Wrapper

**ID:** SWR_ELEM_00367
**Title:** IRPImageMap wraps a picture-region mapping produced by diagram export
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPImageMap` interface describes one picture region produced by `IRPDiagram.getPicturesWithImageMap`, mapping the rendered picture file to a model element. pywin32 exposes every JavaDoc getter as a read-only COM property, so the wrapper exposes `interface_name`, `is_guid`, `name`, `picture_file_name`, `points`, `shape`, and `target` as read-only Python properties and registers for the meta class `"ImageMap"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_image_map.py:IRPImageMap` (canonical package; canonical module).
**Last Changed:** 2026-11-29
