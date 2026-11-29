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
**Title:** IRPStatechart inherited behavior and Eclipse/edge APIs need live follow-up
**Status:** Blocked
**Priority:** Medium
**Description:**
The wrapper and fake-COM tests cover the JavaDoc/pywin32 contract. Two blockers were resolved on 2026-11-29: `getInheritsFrom` returns the base chart once the derived class's documented `is_behavior_overriden` flag is cleared (verified by a populated live identity test); `overrideInheritance` / `unoverrideInheritance` are user-approved runtime stubs because the live COM server returns `E_NOTIMPL` (`-2147467263`) even with a verified inherited base chart. Two remaining live blockers are user-approved skips (2026-11-29, P0 blocker ledger rows, issue #202): `AddNewEdgeByType` returns COM error `-2147221498` for all four JavaDoc-listed connector types with real graph nodes, and `OpenDiagramView` returns COM error `-2147221504` — JavaDoc scopes it to Rhapsody-Eclipse integration, and binding through `get_statechart_diagram()` did not expose `openDiagramView` on the statechart diagram COM object (its `openDiagram()` does work). Both wrappers retain their exact catalogued direct bindings; the skips are deviations, not passes, and no stub was substituted.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_statechart.py:IRPStatechart` and `tests/integration/models/com/telelogic/rhapsody/core/test_irp_statechart.py` (live blockers tracked in `docs/reports/sync-todo/Group-classifiers.md`).
**Last Changed:** 2026-11-29
