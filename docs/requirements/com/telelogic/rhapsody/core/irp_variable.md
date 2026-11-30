## SWR_ELEM_00424: IRPVariable wrapper

**ID:** SWR_ELEM_00424
**Title:** IRPVariable wraps the typed base interface for attributes, arguments and tags
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPVariable` JavaDoc interface extends `IRPUnit` and declares the
accessors `getDeclaration`/`setDeclaration`, `getDefaultValue`/`setDefaultValue`,
`getType`/`setType`, `getValueSpecifications`, the two `add*DefaultValue`
methods and `setTypeDeclaration`. The Python `IRPVariable` shall expose
`declaration`, `default_value`, `type` and `value_specifications` as properties
(setters only where JavaDoc declares one) and keep the three method-shaped
members as methods.

Bindings follow `docs/reports/pywin32_authority.json`: `declaration`,
`defaultValue`, `type` and `valueSpecifications` are pywin32 **properties**
(read/written with `get_com_property`/`set_com_property` behind the Python
properties); `addElementDefaultValue`, `addStringDefaultValue` and
`setTypeDeclaration` are pywin32 **methods** called with `call_com`. The old
`setTypeDeclaration` TODO claiming a silent no-op was disproved live: passing a
real classifier name makes `type` resolve to that classifier. The module uses
`from __future__ import annotations`.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_variable.py:IRPVariable
(split from the legacy combined `irp_variables.py` during the §2 canonical move;
7 legacy dual-binding call sites migrated)
**Last Changed:** 2026-11-30
