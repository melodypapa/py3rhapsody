## SWR_ELEM_00422: IRPTemplateInstantiationParameter wrapper

**ID:** SWR_ELEM_00422
**Title:** IRPTemplateInstantiationParameter wraps one argument of a Rhapsody template instantiation
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPTemplateInstantiationParameter` JavaDoc interface extends
`IRPModelElement` and declares `getArgValue` / `setArgValue` and `getType` /
`setType`. The Python `IRPTemplateInstantiationParameter` shall expose `arg_value`
as a read/write string property and `type` as a read/write `IRPClassifier`
property, and register itself for meta class `"TemplateInstantiationParameter"`.

Bindings follow `docs/reports/pywin32_authority.json`: `argValue` and `type` are
pywin32 **properties**, read/written with `get_com_property` /
`set_com_property` behind the Python properties. Because the instantiation
parameter collection yields `IRPModelElement`-typed dispatches, the class
declares `_PYWIN_INTERFACE = "IRPTemplateInstantiationParameter"` so the base
constructor casts the dispatch before any member access. The module uses
`from __future__ import annotations`.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_template_instantiation_parameter.py:IRPTemplateInstantiationParameter
(split from the legacy combined `irp_templates.py` during the §2 canonical move;
4 legacy dual-binding call sites migrated)
**Last Changed:** 2026-11-30
