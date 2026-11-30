## SWR_ELEM_00421: IRPTemplateParameter wrapper

**ID:** SWR_ELEM_00421
**Title:** IRPTemplateParameter wraps a Rhapsody template parameter
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPTemplateParameter` JavaDoc interface extends `IRPVariable` and declares
`getParameterKind` / `setParameterKind`, `getRepresentative` / `setRepresentative`
and the zero-parameter `setClassType()`. The Python `IRPTemplateParameter`
shall expose `parameter_kind` and `representative` as read/write properties and
`set_class_type()` as a zero-argument method, and register itself for meta class
`"TemplateParameter"`.

Bindings follow `docs/reports/pywin32_authority.json`: `parameterKind` and
`representative` are pywin32 **properties** (read/written with
`get_com_property` / `set_com_property` behind the Python properties), while
`setClassType` is a pywin32 **method** with zero parameters, called with
`call_com(lambda: self._com.setClassType())`. Because `addNewAggr` returns an
`IRPModelElement`-typed dispatch, the class declares
`_PYWIN_INTERFACE = "IRPTemplateParameter"` so the base constructor casts the
dispatch to the real interface before any member access. The module uses
`from __future__ import annotations`.

**Known live limitation:** assigning `parameter_kind` through the exact
`parameterKind` COM property is accepted by the COM binding but leaves the value
unchanged on this Rhapsody build (observed 2026-11-30). The binding is retained
per §4 and the unmet live behaviour is recorded as a blocker; `set_class_type()`
does set the kind to `"class"` live.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_template_parameter.py:IRPTemplateParameter
(split from the legacy combined `irp_templates.py` during the §2 canonical move;
5 legacy dual-binding call sites migrated)
**Last Changed:** 2026-11-30
