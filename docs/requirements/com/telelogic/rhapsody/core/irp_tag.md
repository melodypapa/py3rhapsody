## SWR_ELEM_00423: IRPTag wrapper

**ID:** SWR_ELEM_00423
**Title:** IRPTag wraps a Rhapsody tag defined locally or inherited from a profile
**Status:** Implemented
**Priority:** Medium
**Description:**
The `IRPTag` JavaDoc interface extends `IRPVariable` and declares the property
accessors `getBase`, `getFromProfile`, `getMultiplicity`/`setMultiplicity`,
`getTagMetaClass`/`setTagMetaClass` and `getValue`/`setValue`, plus the
two-collection `setTagContextValue(elements, multiplicities)`. The Python
`IRPTag` shall expose `base`, `from_profile`, `multiplicity`, `tag_meta_class`
and `value` as properties (with setters where JavaDoc declares one) and
`set_tag_context_value` as a method, and register itself for meta class
`"Tag"`.

Bindings follow `docs/reports/pywin32_authority.json`: `base`, `fromProfile`,
`multiplicity`, `tagMetaClass` and `value` are pywin32 **properties**
read/written with `get_com_property`/`set_com_property`; `setTagContextValue`
is a pywin32 **method** whose two `IRPCollection` wrappers are unwrapped at the
COM boundary. `addNewAggr("Tag", ...)` returns an `IRPModelElement`-typed
dispatch, so the class declares `_PYWIN_INTERFACE = "IRPTag"`. The module uses
`from __future__ import annotations`.

**Known live limitation:** `base` is `None` for locally added tags and for tags
defined in a profile or stereotype on this Rhapsody build (observed 2026-11-30);
JavaDoc scopes it to stereotype/profile tags. The exact catalog property binding
is retained and the observed contract is asserted in the integration test.

**Implementation:** src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_tag.py:IRPTag
(split from the legacy combined `irp_variables.py` during the §2 canonical move;
8 legacy dual-binding call sites migrated, 1 missing wrapper added)
**Last Changed:** 2026-11-30
