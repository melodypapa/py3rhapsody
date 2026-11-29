## SWR_ELEM_00372: IRPGraphElement Wrapper

**ID:** SWR_ELEM_00372
**Title:** IRPGraphElement wraps a graphical element placed on a diagram
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPGraphElement` interface describes a graphical element on a diagram: its containing diagram and graphical parent, associated model object, linked images and image layout, interface name, and its graphical and free-form properties. pywin32 exposes the image, layout, interface-name, parent, and model-object accessors as COM properties, so the Python surface uses properties for those and methods for the remaining method-shaped members. The wrapper is the base class of the synced `IRPGraphNode` and `IRPGraphEdge` wrappers and registers for the meta class `"GraphElement"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_graph_element.py:IRPGraphElement` (canonical package; canonical module).
**Last Changed:** 2026-11-29
