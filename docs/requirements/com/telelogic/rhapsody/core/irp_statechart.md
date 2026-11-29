## SWR_ELEM_00011: IRPStatechart Wrapper

**ID:** SWR_ELEM_00011
**Title:** IRPStatechart wraps the statechart elements underlying a statechart diagram
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPStatechart` interface represents the statechart elements underlying a statechart; the diagram itself is represented by `IRPStatechartDiagram`. The Python `IRPStatechart` shall extend `IRPClass`, register for COM meta class `"Statechart"`, and expose its JavaDoc-owned methods with snake_case names. Five pywin32 properties (`graphicalElements`, `isMainBehavior`, `isOverridden`, `itsClass`, and `rootState`) shall be exposed as read-only Python properties (`graphical_elements`, `is_main_behavior`, `is_overridden`, `its_class`, and `root_state`). The JavaDoc members `addNewAcceptEventAction` and `addNewAcceptTimeEvent` remain callable Python stubs raising `NotImplementedError` because neither is exposed by the registered pywin32 interface. `overrideInheritance` and `unoverrideInheritance` are present in the pywin32 catalog but are user-approved runtime stubs (2026-11-29) because the live COM server returns `E_NOTIMPL` (`-2147467263`); these stubs raise before dispatch and are asserted at both test layers.
Every COM binding shall call exactly one catalogued member using `call_com` for methods or the COM property helpers for properties. Calls returning graph interfaces shall construct their specific wrapper directly because those pywin32 interfaces do not expose the model-element `metaClass` property required by `wrap()`. The `getPictureAs` and `getPicturesWithImageMap` COM calls return the filenames and output image-map collections as a pywin32 tuple; the Python wrapper returns the filename collection and replaces the passed collection wrapper's COM object with the returned image-map collection.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_statechart.py:IRPStatechart` (renamed from `RPStatechart`; canonical package move completed; direct pywin32 members and property shapes verified against the registered typelib; 2 JavaDoc-only members documented as unavailable; 2 catalog-exposed members converted to user-approved runtime stubs).
**Last Changed:** 2026-11-29

---

## SWR_ELEM_00036: IRPStatechart live integration limitations

**ID:** SWR_ELEM_00036
**Title:** IRPStatechart inherited behavior and graphical-only edge API need live follow-up
**Status:** Blocked
**Priority:** Medium
**Description:**
The wrapper and fake-COM tests cover the JavaDoc/pywin32 contract. `overrideInheritance` and `unoverrideInheritance` are `java-api-not-implemented` stubs: the Java API probe reports `RhapsodyRuntimeException: Not implemented`, so both wrappers raise `NotImplementedError` before dispatch and both mirrored test layers assert it. For `getInheritsFrom`, an earlier fixture with separate base and derived statecharts returned no inherited chart. The API getting-started PDF clarified the positive fixture: create a class generalization, create the statechart on the base class only, then obtain it through `derived_class.statechart`. With that setup, the getter returns the exact base chart; the populated live assertion is `tests/integration/models/com/telelogic/rhapsody/core/test_irp_statechart.py::TestIRPStatechartIntegration::test_get_inherits_from_returns_base_statechart`. `OpenDiagramView` is documented as internal to Rhapsody-Eclipse integration; the standalone Python COM wrapper deliberately raises `NotImplementedError` before dispatch, verified in unit and integration tests. The remaining live blocker is `AddNewEdgeByType`, which returned COM error `-2147221498` for JavaDoc-listed connector types with real diagram nodes. Its catalog binding is retained; no failure-accepting assertions were added.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_statechart.py:IRPStatechart` and `tests/integration/models/com/telelogic/rhapsody/core/test_irp_statechart.py` (live blockers tracked in `docs/reports/sync-todo/Group-classifiers.md`).
**Last Changed:** 2026-11-29
