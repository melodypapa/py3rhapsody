## SWR_ELEM_00361: IRPGraphEdge Wrapper

**ID:** SWR_ELEM_00361
**Title:** IRPGraphEdge wraps a graphical edge between two graph elements
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPGraphEdge` interface represents a graphical edge that connects two `IRPGraphElement` instances and extends `IRPGraphElement`. The wrapper owns five JavaDoc members: the read-only `source` and `target` properties (pywin32 exposes the JavaDoc `getSource`/`getTarget` accessors as bare COM properties) plus the `embedFlow`, `embedNewFlow`, and `getContainingArrow` methods. The wrapper registers for the meta class `"GraphEdge"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_graph_edge.py:IRPGraphEdge` (canonical package; canonical module).
**Last Changed:** 2026-11-29
