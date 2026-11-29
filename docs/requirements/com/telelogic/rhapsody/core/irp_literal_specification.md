## SWR_ELEM_00057: IRPLiteralSpecification Wrapper

**ID:** SWR_ELEM_00057
**Title:** IRPLiteralSpecification exposes its value through the pywin32 value property
**Status:** Implemented
**Priority:** Low
**Description:**
The `IRPLiteralSpecification` JavaDoc interface is used in contexts where a
single value must be stored. The Python `IRPLiteralSpecification` shall extend
`IRPValueSpecification`, register itself for meta class `"LiteralSpecification"`,
and expose the stored string value.

Pywin32 exposes the JavaDoc `getValue` / `setValue` pair as a single read/write
`value` property, so the wrapper uses `get_com_property` and
`set_com_property` and exposes it as `@property` with a setter. The module uses
`from __future__ import annotations` with unquoted type references.

The canonical module is
`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_literal_specification.py`;
the class was split out of the shared `irp_values.py` module in its own sync run.
Unit tests in the mirrored unit path use only fake COM objects and give 100%
statement/branch coverage of the wrapper. The mirrored integration test creates
a real class attribute with multiplicity `0..*`, adds a real string default
value through `IRPVariable.addStringDefaultValue`, asserts the value round-trip,
and deletes the owning package during cleanup. Live assertions run on Windows
against a freshly launched hidden-UI Rhapsody instance.
**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_literal_specification.py:IRPLiteralSpecification
**Last Changed:** 2026-11-29
