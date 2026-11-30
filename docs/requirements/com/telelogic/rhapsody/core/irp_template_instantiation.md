## SWR_ELEM_00420: IRPTemplateInstantiation wrapper

**ID:** SWR_ELEM_00420
**Title:** IRPTemplateInstantiation wraps a Rhapsody template instantiation
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPTemplateInstantiation` JavaDoc interface extends `IRPModelElement` and
declares "get property templateInstantiationParameters" via
`getTemplateInstantiationParameters()`. The Python `IRPTemplateInstantiation`
shall expose that COM property as the read-only `template_instantiation_parameters`
property returning an `IRPCollection`, and register itself for meta class
`"TemplateInstantiation"`.

Every COM call targets exactly one pywin32-exposed member from
`docs/reports/pywin32_authority.json`: `templateInstantiationParameters` is a
pywin32 **property** read with `get_com_property` behind the Python property.
The module uses `from __future__ import annotations`.

The Java interface is not a Python-only API: the sole owned member is a direct
pywin32 property binding; there are no `NotImplementedError` stubs and no
deprecated members.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_template_instantiation.py:IRPTemplateInstantiation
(split from the legacy combined `irp_templates.py` during the §2 canonical move;
1 legacy dual-binding call site migrated)
**Last Changed:** 2026-11-30
