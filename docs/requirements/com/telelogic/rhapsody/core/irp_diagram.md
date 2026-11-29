## SWR_ELEM_00008: IRPDiagram Wrapper

**ID:** SWR_ELEM_00008
**Title:** IRPDiagram wraps the base interface for all Rhapsody diagram types
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPDiagram` JavaDoc interface represents the base diagram type in Rhapsody
models. The Python `IRPDiagram` shall extend `IRPUnit`, register itself for the
meta class `"ActivityDiagram"`, and expose every JavaDoc-owned member through
the pywin32 contract.

`graphical_elements` is a catalog property read with `get_com_property`. The
remaining members are method-shaped COM calls made through `call_com` with the
exact camelCase member name. Eight JavaDoc members that the registered pywin32
interface does not expose (`createDiagramView`, `getCustomViews`,
`getDiagramViewOf`, `getDiagramViews`, `isDiagramView`, `rearrangePorts`,
`setCustomViews`, `updateViewOnServer`) are preserved as Java-signature
`NotImplementedError` stubs and recorded in `documented_unavailable`.

`get_picture(filename)`, `get_picture_as(first_file_name, image_format,
get_image_maps, diagram_map)`, and `get_picture_ex(filename, export_scale,
smart_zoom)` follow the JavaDoc file-output contracts; `open_diagram_view()`
returns the wrapped `IRPAXViewCtrl`.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_diagram.py`; the class
was split out of the shared `irp_diagrams.py` module in its own sync run. Unit
tests in the mirrored unit path use only fake COM objects and give 100%
statement/branch coverage of the wrapper. Integration tests in the mirrored
integration path create real object-model diagrams and exercise the members
whose live preconditions can be met; `add_new_edge_by_type` (live COM error
`-2147221498` for the anchor fixture) and `open_diagram_view` (needs a diagram
view created by a documented stub) remain live blockers.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_diagram.py:IRPDiagram
**Last Changed:** 2026-11-30
