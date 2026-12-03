## SWR_ELEM_00385: IRPSequenceDiagram Wrapper

**ID:** SWR_ELEM_00385
**Title:** IRPSequenceDiagram wraps sequence diagrams in a Rhapsody model
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPSequenceDiagram` JavaDoc interface represents sequence diagrams in a
Rhapsody model. The Python `IRPSequenceDiagram` shall extend `IRPDiagram`,
register itself for the meta class `"SequenceDiagram"`, and expose both
JavaDoc-owned members through the pywin32 contract.

`get_logical_collaboration` returns the wrapped `IRPCollaboration` underlying
the diagram. `get_related_use_cases` is marked "For internal use only" in the
JavaDoc and returns an `IRPCollection`. Both are method-shaped COM calls made
through `call_com` with the exact camelCase member names.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_sequence_diagram.py`;
the class was split out of the shared `irp_diagram_types.py` module in its own
sync run. Unit tests in the mirrored unit path use only fake COM objects and
give 100% statement/branch coverage of the wrapper. Integration tests in the
mirrored integration path create real sequence diagrams and exercise both
members; no public API attaches a use case to a sequence diagram, so
`get_related_use_cases` asserts the documented empty collection.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_sequence_diagram.py:IRPSequenceDiagram
**Last Changed:** 2026-11-30
