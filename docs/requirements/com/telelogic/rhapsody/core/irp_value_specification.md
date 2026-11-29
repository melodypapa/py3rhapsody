## SWR_ELEM_00062: IRPValueSpecification Wrapper

**ID:** SWR_ELEM_00062
**Title:** IRPValueSpecification canonical base wrapper
**Status:** Implemented
**Priority:** Low
**Description:**
The `IRPValueSpecification` JavaDoc interface represents the UML concept of a
value specification and serves as the base interface for
`IRPContextSpecification`, `IRPInstanceValue` and `IRPLiteralSpecification`.

The interface declares no members of its own; all behavior is inherited from
`IRPModelElement`. The Python `IRPValueSpecification` therefore extends
`IRPModelElement`, registers itself for meta class `"ValueSpecification"`, and
adds no bindings. This is a complete parity match: 0 Java members, 0 pywin32
members, 0 deviations.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_value_specification.py`;
the class was split out of the retired shared `irp_values.py` module in its own
sync run, with its subclasses' imports updated. Unit tests in the mirrored unit
path use only fake COM objects and give 100% statement/branch coverage of the
wrapper. The mirrored integration test creates a real literal default value and
asserts it resolves to this base wrapper, deleting the owning package during
cleanup.
**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_value_specification.py:IRPValueSpecification
**Last Changed:** 2026-11-29
