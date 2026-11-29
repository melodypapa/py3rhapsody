## SWR_ELEM_00011: IRPStatechart Wrapper

**ID:** SWR_ELEM_00011
**Title:** IRPStatechart wraps the statechart elements underlying a statechart diagram
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPStatechart` interface represents the statechart elements underlying a statechart; the diagram itself is represented by `IRPStatechartDiagram`. The Python `IRPStatechart` shall extend `IRPClass`, register for COM meta class `"Statechart"`, and expose its JavaDoc-owned methods with snake_case names. Five pywin32 properties (`graphicalElements`, `isMainBehavior`, `isOverridden`, `itsClass`, and `rootState`) shall be exposed as read-only Python properties (`graphical_elements`, `is_main_behavior`, `is_overridden`, `its_class`, and `root_state`). The JavaDoc members `addNewAcceptEventAction` and `addNewAcceptTimeEvent` remain callable Python stubs raising `NotImplementedError` because neither is exposed by the registered pywin32 interface.
Every COM binding shall call exactly one catalogued member using `call_com` for methods or the COM property helpers for properties. Calls returning graph interfaces shall construct their specific wrapper directly because those pywin32 interfaces do not expose the model-element `metaClass` property required by `wrap()`. The `getPictureAs` and `getPicturesWithImageMap` COM calls return the filenames and output image-map collections as a pywin32 tuple; the Python wrapper returns the filename collection and replaces the passed collection wrapper's COM object with the returned image-map collection.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_statechart.py:IRPStatechart` (renamed from `RPStatechart`; canonical package move completed; direct pywin32 members and property shapes verified against the registered typelib; 2 JavaDoc-only members documented as unavailable).
**Last Changed:** 2026-11-25

---

## SWR_ELEM_00036: IRPStatechart live integration limitations

**ID:** SWR_ELEM_00036
**Title:** IRPStatechart inherited behavior and Eclipse/edge APIs need live follow-up
**Status:** Blocked
**Priority:** Medium
**Description:**
The wrapper and fake-COM tests cover the JavaDoc/pywin32 contract. `overrideInheritance` and `unoverrideInheritance` are now `java-api-not-implemented` stubs: the Java API probe reports `RhapsodyRuntimeException: Not implemented`, which is authoritative evidence the catalog-exposed COM members are unavailable on this runtime; the wrappers raise `NotImplementedError` before dispatch and both mirrored test layers assert it. Remaining live blockers: `AddNewEdgeByType` returns COM error `-2147221498` for JavaDoc-listed connector types with real diagram nodes; `OpenDiagramView` returns `-2147221504` and JavaDoc scopes it to Rhapsody-Eclipse integration; `getInheritsFrom` returned no statechart even with a real class generalization and base/derived charts. Those three keep their catalogued direct bindings; no exception assertion or stub was substituted for them.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_statechart.py:IRPStatechart` and `tests/integration/models/com/telelogic/rhapsody/core/test_irp_statechart.py` (live blockers tracked in `docs/reports/sync-todo/Group-classifiers.md`).
**Last Changed:** 2026-11-29
