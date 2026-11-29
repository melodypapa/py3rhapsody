## SWR_ELEM_00064: IRPAssociationRole Wrapper

**ID:** SWR_ELEM_00064
**Title:** IRPAssociationRole wraps association roles in communication diagrams
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPAssociationRole` interface represents the association roles that link objects in communication diagrams. The Python wrapper shall register for the meta class `"AssociationRole"`, expose `get_classifier_roles` and `get_formal_relations` as methods calling the exact pywin32 methods `getClassifierRoles` / `getFormalRelations` through `call_com`, and expose `role_type` as a read-only Python property backed by the typelib `roleType` property. The legacy `_get_method_or_property` accessors are removed. JavaDoc marks `getRoleType` as "For internal use only"; no COM or JavaDoc API creates an authentic `AssociationRole` element (`changeTo("AssociationRole")` fails with `-2147221494`), so live verification of this class's own members requires approved skips.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_association_role.py:IRPAssociationRole` (canonical package; direct pywin32 bindings).
**Last Changed:** 2026-11-29
