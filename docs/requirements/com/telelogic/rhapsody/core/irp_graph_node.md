## SWR_ELEM_00364: IRPGraphNode Wrapper

**ID:** SWR_ELEM_00364
**Title:** IRPGraphNode wraps a graphical node and its widget state
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPGraphNode` interface represents a graphical node in a diagram and extends `IRPGraphElement`. The wrapper owns six JavaDoc members: the `bringToFront`, `hideAllPorts`, `sendToBack`, and `showAllPorts` methods, plus the `isPanelWidget` read-only property and the writable `panelWidgetInstancePath` property (exposed in Python as `is_panel_widget` and `panel_widget_instance_path`). The wrapper registers for the meta class `"GraphNode"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_graph_node.py:IRPGraphNode` (canonical package; canonical module).
**Last Changed:** 2026-11-29
