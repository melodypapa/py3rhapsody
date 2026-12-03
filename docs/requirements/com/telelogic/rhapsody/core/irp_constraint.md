## SWR_ELEM_00052: IRPConstraint Wrapper

**ID:** SWR_ELEM_00052
**Title:** IRPConstraint inherits annotation anchors and exposes affected elements through constraintsByMe
**Status:** Implemented
**Priority:** Low
**Description:**
The `IRPConstraint` JavaDoc interface represents a constraint element and extends
`IRPAnnotation`. The Python `IRPConstraint` shall extend `IRPAnnotation`, register
itself for meta class `"Constraint"`, and expose the model elements affected by
the constraint. It inherits the annotation anchor API.

Pywin32 exposes the JavaDoc `getConstraintsByMe` accessor as a read-only
`constraintsByMe` property read with `get_com_property`. The wrapper declares
`_PYWIN_INTERFACE = "IRPConstraint"` so generic aggregate dispatches are cast
once during construction; the property itself performs no interface probing or
accessor-level cast. The module uses `from __future__ import annotations` with
unquoted type references.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_constraint.py`; the
class was split out of the shared `irp_misc.py` module in its own sync run.
Mirrored unit tests use fake COM and provide 100% statement/branch coverage.
The live integration tests create a real constraint and class in a test package,
anchor the class through inherited `add_anchor`, and verify that
`constraints_by_me` contains that same class; a separate case verifies the
empty state. The test package is deleted during cleanup.
**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_constraint.py:IRPConstraint
**Last Changed:** 2026-11-30
