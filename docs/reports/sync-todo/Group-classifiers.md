# Sync todo — `classifiers`

**16 classes** · ✅ 11 archived · ⚠️ 3 complete with deviation · ⬜ 2 open

One row per sync run. A step is ticked only when its evidence lands; a row is archived only after all eight steps pass. Binding rule: one pywin32-exposed COM member per call — `call_com(lambda: self._com.Name(...))` for methods, `get_com_property` / `set_com_property` for properties; catalog-absent sites are blockers, never blind migrations. Canonical package: `src/rhapsody_cli/models/com/telelogic/rhapsody/core/`, mirrored tests under `tests/{unit,integration}/models/com/telelogic/rhapsody/core/`.

Merged from `Group-classifiers-1.md`, `Group-classifiers-2.md`; the per-row content is unchanged.

## Step legend

| Step | Meaning |
| --- | --- |
| ① §1 | publish the per-run checklist with a subtask per target-owned JavaDoc member |
| ② §2 | resolve the wrapper, inheritance, exports, and tests; move to the canonical package |
| ③ §3 | reconcile every owned member against JavaDoc, pywin32, and the Python wrapper |
| ④ §4 | failing fake-COM unit tests first, then migrate the legacy sites |
| ⑤ §5 | integration coverage on the mirrored path; live run on Windows |
| ⑥ §6 | update the per-class requirement document |
| ⑦ §7 | update the per-class RST page and its toctree entry |
| ⑧ §8 | run the validator, `verify_sync.py`, skill tests, both suites, and the quality gate |

`[x] §2` on every row records the 2026-11-24 bulk package move; other steps show their evidence inline when it differs from the legend.

## At a glance

| # | Class | Interface | Legacy source | Sites | Owned | Steps | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `irp_statechart_api_report` | IRPStatechart | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_statechart.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |
| 2 | `irp_stereotype_api_report` | IRPStereotype | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_stereotype.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |
| 3 | `irp_actor_api_report` | IRPActor | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_actor.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 4 | `irp_exception_api_report` | IRPException | — | — | 0 | 0/8 | ⬜ open |
| 5 | `irp_extension_point_api_report` | IRPExtensionPoint | — | — | 0 | 0/8 | ⬜ open |
| 6 | `irp_classifier_remediation` | IRPClassifier | — | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 7 | `irp_association_class_remediation` | IRPAssociationClass | — | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 8 | `irp_operation_remediation` | IRPOperation | — | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 9 | `irp_class_remediation` | IRPClass | — | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 10 | `irp_use_case_remediation` | IRPUseCase | — | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |
| 11 | `irp_interface_item_remediation` | IRPInterfaceItem | — | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 12 | `irp_classifier_api_report` | IRPClassifier | `models/elements/classifiers/model_classifier.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 13 | `irp_operation_api_report` | IRPOperation | `models/elements/classifiers/model_operation.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 14 | `irp_association_class_api_report` | IRPAssociationClass | `models/elements/classifiers/model_association_class.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 15 | `irp_interface_item_api_report` | IRPInterfaceItem | `models/elements/classifiers/model_interface_item.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 16 | `irp_usecase_api_report` | IRPUseCase | `models/elements/classifiers/model_usecase.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |

## Row details

<details>
<summary><code>irp_statechart_api_report</code> · IRPStatechart · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-29):** all target integration cases pass or are user-approved skips, and all other gates pass; class is `⚠️ complete with deviation`. Member-level blockers stay open: two runtime stubs and two approved skips, each with a P0 ledger row and issue #202. This completes API-sync work, not live verification of the skipped members.
- **Note:** the wrapper/tests had already been moved to the canonical package. Registered typelib was available on 2026-11-25; `docs/reports/com/telelogic/rhapsody/core/IRPStatechart_api_report.md` and the catalog entry were generated. JavaDoc declares 32 owned members; validator reports 0 actionable deviations after the sync.
- **Audit (2026-11-26):** compliant with the current rhapsody-sync rules. Validator 0 actionable (2 `not-exposed` stubs: `addNewAcceptEventAction`, `addNewAcceptTimeEvent`); every catalog-exposed member keeps its COM binding, including `overrideInheritance`, `unoverrideInheritance`, and `addNewEdgeByType`, whose live failures stay open blockers. `verify_sync` passes, including `--strict-getters`. Unit 33 passed at 96 statements / 50 branches (100%); skill harness 90 passed; live statechart integration 26 passed. Step 5 stays open on live blockers only.
- [x] ① §1 — per-run checklist published with all 32 owned JavaDoc members and 9 getter fixture rows; inherited APIs tracked separately.
- [x] ② §2 — JavaDoc package, canonical wrapper, exports, mirrored unit/integration paths confirmed; no shim or class move required.
- [x] ③ §3 — typelib catalog refreshed and manual exception decisions preserved; all 32 JavaDoc members reconciled. `addNewAcceptEventAction` and `addNewAcceptTimeEvent` are documented-unavailable; all other bindings match catalog member and shape. `validate_interface.py IRPStatechart --source authority`: 0 actionable deviations.
- [x] ④ §4 — updated fake-COM tests failed first (21 red), then passed; focused file 33 passed; full unit suite 2192 passed. Coverage: `PYTHONPATH=src python -m pytest tests/unit/models/com/telelogic/rhapsody/core/test_irp_statechart.py --cov=rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statechart --cov-report=term-missing -q -o addopts=` → 96 statements, 50 branches, 0 missing/partial, 100.00%.
- [x] ⑤ §5 — mirrored test file now passes **29** live tests with **2 user-approved skips**. Windows live run 2026-11-29 on a freshly launched Rhapsody 10.03: `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_statechart.py --rhapsody-hidden-ui -q -o addopts=` → **29 passed** in 29.26s, 0 failed / 0 skipped / 0 xfail. **Resolved:** `get_inherits_from()` now has a populated live test (`test_get_inherits_from_returns_base_class_statechart`) — a derived class inherits the base chart once its documented `is_behavior_overriden` flag is cleared; the test asserts identity with the real base chart. **User-approved runtime stubs:** `override_inheritance()` / `unoverride_inheritance()` raise `NotImplementedError` before COM dispatch (COM `-2147467263` / `E_NOTIMPL` even with a verified inherited base chart); approved by the user on 2026-11-29, recorded in the P0 ledger with approval dates, and asserted as `pytest.raises(NotImplementedError)` in both mirrored test files. **User-approved deviation:** `add_new_edge_by_type` → COM `-2147221498` for all four JavaDoc-listed metaTypes with real source/target graph nodes; user approved a live skip on 2026-11-29, recorded in the P0 blocker ledger with issue #202, and `test_add_new_edge_by_type_is_user_approved_skip` carries `@pytest.mark.skip(reason=...)`. The skip is a deviation, not a pass; the exact catalog binding is retained. **User-approved deviation:** `open_diagram_view()` → COM `-2147221504` with hidden and visible GUI; JavaDoc scopes it to Rhapsody-Eclipse integration, and binding through `get_statechart_diagram()` did not expose `openDiagramView` on the statechart diagram COM object (its `openDiagram()` does work). User approved a live skip on 2026-11-29, recorded in the P0 blocker ledger with issue #202, and `test_open_diagram_view_is_user_approved_skip` carries `@pytest.mark.skip(reason=...)`. Both skips are deviations, not passes; the exact catalog bindings are retained. No unskipped target failure remains.
- [x] ⑥ §6 — moved stable `SWR_ELEM_00011` into `docs/requirements/com/telelogic/rhapsody/core/irp_statechart.md`; added blocked live-limitation requirement `SWR_ELEM_00036`.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_statechart.rst` documents all 32 public members; added to the package toctree and updated the legacy element label.
- [x] ⑧ §8 — report regenerated with `python scripts/validate_model_api.py IRPStatechart --source authority --path docs/reports` (0 actionable; 2 documented-unavailable stubs; 30 correct bindings); getter matrix/diff regenerated by script. `verify_sync.py IRPStatechart --strict-getters` green (5 property rows OK); skill harness 90 passed; full unit suite 2199 passed; focused coverage 96 statements / 50 branches, 100.00%; integration collection 26 tests; ruff/black/mypy clean. Row stays open only for §5 live blockers above.
- [x] ⑧ §8 (re-run 2026-11-29, current main `7e91f71`, macOS) — validator 0 actionable; `verify_sync.py IRPStatechart --strict-getters` green; focused unit 33 passed, coverage 96 statements / 50 branches, 100.00%; skill harness 90 passed; full unit suite 2370 passed; integration collection 26 tests (macOS: collection-only, §5 live blockers unchanged and still open).
- [x] ⑧ §8 (re-run 2026-11-29, branch `feature/classifiers-api-sync`, Windows) — `validate_interface.py IRPStatechart --source authority`: no actionable deviations (2 `not-exposed` stubs); `verify_sync.py IRPStatechart --strict-getters` green, including the two `runtime-stub` ledger rows with approval dates and both user-approved skip markers. Focused unit 33 passed → 94 statements, 46 branches, 0 missing/partial, 100.00%; skill harness 90 passed; full unit suite 2422 passed; live integration 29 passed / 0 failed / 2 user-approved skips (`test_add_new_edge_by_type_is_user_approved_skip`, `test_open_diagram_view_is_user_approved_skip`). Report regenerated from authority; requirement doc and P0 blocker ledger updated. ruff/black/mypy clean. Row set to `⚠️ complete with deviation`; all four member-level blockers stay open.

</details>

<details>
<summary><code>irp_stereotype_api_report</code> · IRPStereotype · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-29):** all non-skipped live tests and gates pass; `icon` remains a recorded P0 blocker (no documented setter or icon-file API), so the class is complete with deviation, not archived.
- **Note:** wrapper and unit test were already in the canonical package; report-declared package verified against JavaDoc. The typelib reports 6 Java-owned members, 5 COM members (2 methods + 3 properties), with `isNewTerm` readable and writable.
- [x] ① §1 — published a six-member checklist and getter matrix; inherited IRPClassifier/IRPUnit/IRPModelElement members kept separate.
- [x] ② §2 — canonical wrapper and unit test confirmed; no compatibility shim. Added the missing mirrored integration test package file and per-class docs.
- [x] ③ §3 — generated `IRPStereotype_api_report.md` and appended only the live typelib catalog/signature entry, preserving other interfaces. Converted `icon`, `is_new_term` (read/write), and `of_meta_class` to properties; report has 0 actionable deviations. `setIsNewTerm` maps to the writable `isNewTerm` property setter.
- [x] ④ §4 — three property-shape tests failed first; implementation then passed focused unit (7 passed) and full unit (2198 passed). Coverage: `PYTHONPATH=src python -m pytest tests/unit/models/com/telelogic/rhapsody/core/test_irp_stereotype.py --cov=rhapsody_cli.models.com.telelogic.rhapsody.core.irp_stereotype --cov-report=term-missing -q -o addopts=` → 21 statements, 4 branches, 0 missing/partial, 100.00%.
- [x] ⑤ §5 — 5 live tests pass (add/remove metaclass, `is_new_term` round-trip, populated `of_meta_class`, and new stereotype icon empty-state). Windows live run 2026-11-29 on a freshly launched Rhapsody 10.03 (`--rhapsody-hidden-ui`): `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_stereotype.py --rhapsody-hidden-ui -q -o addopts=` → **5 passed** in 28.18s, 0 failed / 0 skipped / 0 xfail. Re-confirmed the open populated getter blocker: JavaDoc `IRPStereotype` declares only `getIcon()` (no setter), and the pywin32 catalog exposes only the read-only `icon` property plus `getIconFileName`/`getOverlayIconFileName` getters — no documented API attaches an icon file. The empty-state test is additional only; the P0 row and `SWR_ELEM_00038` stay open. No fake fixture or exception assertion was substituted.
- [x] ⑥ §6 — created `docs/requirements/com/telelogic/rhapsody/core/irp_stereotype.md` with `SWR_ELEM_00037` and blocked getter requirement `SWR_ELEM_00038`; no Stereotype entry existed in the legacy monolith to move.
- [x] ⑦ §7 — added `docs/api/com/telelogic/rhapsody/core/irp_stereotype.rst` documenting all 5 Python public members and linked it in the package toctree; `verify_sync.py IRPStereotype` passes.
- [x] ⑧ §8 — report regenerated with `python scripts/validate_model_api.py IRPStereotype --source authority --path docs/reports` (0 actionable); getter matrix/diff regenerated by script. `verify_sync.py IRPStereotype --strict-getters` green (`icon` MISSING is a recorded P0 blocker); skill harness 90 passed; full unit suite 2199 passed; focused coverage 21 statements / 4 branches, 100.00%; integration collection 5 tests; ruff/black/mypy clean. Row stays open only for the §5 icon blocker.
- [x] ⑧ §8 (re-run 2026-11-29, branch `feature/classifiers-api-sync`, Windows) — `validate_interface.py IRPStereotype --source authority`: no actionable deviations; `verify_sync.py IRPStereotype --strict-getters` green (`icon` MISSING recorded in the P0 table). Focused unit 7 passed → 21 statements, 4 branches, 0 missing/partial, 100.00%; skill harness 90 passed; full unit suite 2422 passed; live integration 5 passed / 0 failed / 0 skipped. No wrapper, unit, integration, requirement, RST, or report changes were needed. Row marked `⚠️ complete with deviation` on the sole `icon` blocker; the P0 row and `SWR_ELEM_00038` stay open.
- [x] ⑧ §8 (re-run 2026-11-29, current main `7e91f71`, macOS) — validator 0 actionable; `verify_sync.py IRPStereotype --strict-getters` green (`icon` MISSING stays a recorded P0 blocker); focused unit 7 passed, coverage 21 statements / 4 branches, 100.00%; skill harness 90 passed; full unit suite 2370 passed; integration collection 5 tests (macOS: collection-only). At-a-glance row reconciled to 7/8; §5 icon blocker unchanged.
- Getter fixture matrix: `is_new_term`—package stereotype, writable property set to 1 then 0, assert both values, `test_is_new_term`, delete package; `of_meta_class`—package stereotype plus documented `add_meta_class("Class")`, assert `Class` in returned comma-separated metaclasses, `test_of_meta_class`, delete package; `icon`—new package stereotype returns empty, `test_icon_empty_for_stereotype_without_custom_icon`, delete package; positive icon attachment remains blocked under `SWR_ELEM_00038`.

</details>

<details>
<summary><code>irp_actor_api_report</code> · IRPActor · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived.
- **Note:** wrapper and tests were already canonical. Typelib confirms four Java-owned members; pywin exposes `isBehaviorOverriden` as a writable property and lacks the other two Java methods.
- [x] ① §1 — expanded checklist for all four owned members; documented-unavailable members and the behavior-override getter fixture tracked separately.
- [x] ② §2 — JavaDoc package, canonical wrapper/unit/integration paths, inheritance and Actor registration confirmed; no compatibility shim.
- [x] ③ §3 — generated report/catalog/signatures; 0 actionable deviations. `is_behavior_overriden` now maps to the property; `addEventReceptionWithEvent` and `updateContainedDiagramsOnServer(int)` are documented-unavailable stubs with preserved Java signatures.
- [x] ④ §4 — property/unavailable-member tests failed first, then focused unit passed 5 tests; coverage 14 statements / 0 branches, 100.00%.
- [x] ⑤ §5 — 3 tests pass, including the property round-trip and both documented-unavailable stubs through a real actor fixture; no skip/xfail or non-NotImplementedError assertions.
- [x] ⑥ §6 — moved stable `SWR_ELEM_00005` into `docs/requirements/com/telelogic/rhapsody/core/irp_actor.md`.
- [x] ⑦ §7 — added `docs/api/com/telelogic/rhapsody/core/irp_actor.rst` for the 3 Python public members and linked it in the package toctree.
- [x] ⑧ §8 — validator and `verify_sync.py` report 0 actionable deviations; skill harness 49 passed. Full unit suite 2197 passed; full integration suite 468 passed / 8 failed, the same 8 application failures as baseline (467 passed / 8 failed); focused Actor integration 3 passed. Full ruff/black/mypy passed. Sphinx dummy build exited 0 with expected H2 requirement/report-toctree warnings and no API RST diagnostics.
- Getter fixture matrix: `getIsBehaviorOverriden()` / `is_behavior_overriden` — real package-owned actor; set writable property to `True`; assert property reads `True` and round-trip back to `False`; `tests/integration/models/com/telelogic/rhapsody/core/test_irp_actor.py::test_is_behavior_overriden`; delete actor/package.

</details>

<details>
<summary><code>irp_exception_api_report</code> · IRPException · 0/8 steps · ⬜ open</summary>

- **Status (2026-11-29):** still blocked — re-checked `docs/java_api/com/telelogic/rhapsody/core/IRPException.html` and `docs/reports/com/telelogic/rhapsody/core/IRPException_api_report.md`, both absent; `validate_interface.py IRPException --source authority` exits 2 (`JavaDoc not found`). A canonical wrapper and unit test exist but cannot be synced without JavaDoc evidence; no files were changed.
- **Note:** The group ledger's earlier "0 owned methods" note is not JavaDoc evidence and is not accepted as a disposition.
- [ ] ① §1 — blocked because the target JavaDoc file is absent; no owned members can be safely enumerated.
- [ ] ② §2 — `python .agents/skills/rhapsody-sync/scripts/validate_interface.py IRPException --source typelib` exits 2: `IRPException` JavaDoc not found under `docs/java_api`; package cannot be verified against JavaDoc.
- [ ] ③ §3 — blocked by missing `docs/java_api/com/telelogic/rhapsody/core/IRPException.html`; no report was generated. Do not infer the interface has zero owned members from the former ledger note.
- [ ] ④ §4 — not started; wrapper/tests unchanged because JavaDoc evidence is missing.
- [ ] ⑤ §5 — not started; member inventory unavailable.
- [ ] ⑥ §6 — not changed; cannot verify whether an entry exists or determine JavaDoc summary.
- [ ] ⑦ §7 — not changed; cannot document unverified public members.
- [ ] ⑧ §8 — blocked, validator exit 2. Resume only after JavaDoc is restored under `docs/java_api/<package>/IRPException.html`.

</details>

<details>
<summary><code>irp_extension_point_api_report</code> · IRPExtensionPoint · 0/8 steps · ⬜ open</summary>

- **Status (2026-11-29):** still blocked — re-checked `docs/java_api/com/telelogic/rhapsody/core/IRPExtensionPoint.html` and `docs/reports/com/telelogic/rhapsody/core/IRPExtensionPoint_api_report.md`, both absent; `validate_interface.py IRPExtensionPoint --source authority` exits 2 (`JavaDoc not found`). No wrapper or tests exist; nothing was changed.
- **Note:** The group ledger's earlier “0 owned methods” note is not JavaDoc evidence and is not accepted as a disposition.
- [ ] ① §1 — blocked because the target JavaDoc file is absent; no owned members can be safely enumerated.
- [ ] ② §2 — `python .agents/skills/rhapsody-sync/scripts/validate_interface.py IRPExtensionPoint --source typelib` exits 2: JavaDoc not found under `docs/java_api`; package cannot be verified against JavaDoc.
- [ ] ③ §3 — blocked by missing `docs/java_api/com/telelogic/rhapsody/core/IRPExtensionPoint.html`; no report was generated. Do not infer the interface has zero owned members from the former ledger note.
- [ ] ④ §4 — not started; wrappers/tests unchanged because JavaDoc evidence is missing.
- [ ] ⑤ §5 — not started; member inventory unavailable.
- [ ] ⑥ §6 — not changed; cannot verify whether an entry exists or determine JavaDoc summary.
- [ ] ⑦ §7 — not changed; cannot document unverified public members.
- [ ] ⑧ §8 — blocked, validator exit 2. Resume only after JavaDoc is restored under `docs/java_api/<package>/IRPExtensionPoint.html`.

</details>

<details>
<summary><code>irp_classifier_remediation</code> · IRPClassifier · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** Windows live closeout passed; all eight steps archived.
- **Note:** Closed by PR #168 (merged) — removes the COM-only `add_port` wrapper, adds the positive `find_trigger` live assertion, and records the populated `source_artifacts`, `sequence_diagrams`, and `links` fixtures added upstream in #164/#166.
- [x] ① §1 — 46 Java-owned members are inventoried; the 17 Python collection properties have populated identity/value rows in `docs/reports/sync-todo/getter-matrix.md`. The three method getters `get_attributes_including_bases`, `get_interface_items_including_bases`, and `get_relations_including_bases` each have populated assertions.
- [x] ② §2 — canonical wrapper/tests/exports and inherited scope verified; no compatibility shim.
- [x] ③ §3 — 46 Java members match 46 Python members and 46 pywin32 members; 0 actionable deviations. `add_port` is absent; the CLI uses inherited `add_new_aggr`.
- [x] ④ §4 — fake-COM tests and full unit suite pass; focused classifier unit coverage is 132 statements / 58 branches, 100.00%.
- [x] ⑤ §5 — classifier integration file passes 22 tests. Populated getter assertions include attributes, base/derived/generalizations, interface items (including bases), links, nested classifiers, operations, ports, relations (including bases), sequence diagrams, source artifacts, statechart, activity/behavioral diagrams, flows/flow items; `find_trigger` now finds a real triggered operation. Fixtures clean up their test packages. Windows live confirmation 2026-11-29 on a freshly launched Rhapsody 10.03 (`--rhapsody-hidden-ui`): `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_classifier.py --rhapsody-hidden-ui -q -o addopts=` → **22 passed** in 28.01s, 0 failed / 0 skipped / 0 xfail.
- [x] ⑥ §6 — `irp_classifier.md` describes the wrapper without the removed `add_port` helper.
- [x] ⑦ §7
- [x] ⑧ §8 — report regenerated with `python scripts/validate_model_api.py IRPClassifier --source authority --path docs/reports`; getter matrix/diff regenerated by script (12 manually-mapped rows restored where test names do not follow the `test_<property>` convention). `verify_sync.py IRPClassifier --strict-getters` green; skill harness 90 passed; full unit suite 2199 passed; focused coverage 132 statements / 58 branches, 100.00%; integration collection 22 tests; ruff/black/mypy clean. Row stays open only for the §5 full-integration failures outside this class.
- [x] ⑧ §8 (re-run 2026-11-29, current main `7e91f71`, macOS) — validator 0 actionable; `verify_sync.py IRPClassifier --strict-getters` green; focused unit 47 passed, coverage 132 statements / 58 branches, 100.00%; skill harness 90 passed; full unit suite 2370 passed; integration collection 22 tests (macOS: collection-only). At-a-glance reconciled to 8/8; the row remains open pending the Windows live-integration closeout of §5.
- [x] ⑧ §8 (re-run 2026-11-29, branch `feature/classifiers-api-sync`, Windows) — `validate_interface.py IRPClassifier --source authority`: no actionable deviations; `verify_sync.py IRPClassifier --strict-getters` green. Focused unit 47 passed → 132 statements, 58 branches, 0 missing/partial, 100.00%; skill harness 90 passed; full unit suite 2422 passed; live integration 22 passed / 0 failed / 0 skipped. No wrapper, unit, integration, requirement, RST, or report changes were needed — this run closes §5 only. Row archived.

</details>

<details>
<summary><code>irp_association_class_remediation</code> · IRPAssociationClass · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** Windows live closeout passed; all eight steps archived.
- **Baseline:** end1, end2, and is_class are property-shaped; integration test asserts AttributeError on a regular association; test docstring contains stale xfail text.
- [x] ① §1 — 3 owned members (`end1`, `end2`, `is_class` getter/setter) rendered in the 2026-11-24 sync report; getter matrix rows name the two real relation ends from `add_relation_to` / `get_inverse`, the `add_association` fixture, identity assertions, mirrored test path, and package cleanup.
- [x] ② §2
- [x] ③ §3 — `validate_interface.py IRPAssociationClass --source authority` — 3 MATCH, 0 actionable, 0 deviations; `IRPModelElement.add_association(end1, end2, name)` is the documented fixture used by the mirrored integration test.
- [x] ④ §4 — focused unit 6 passed, 20 statements / 0 branches, 100.00%; full unit 2164 passed.
- [x] ⑤ §5 — RESOLVED then superseded by a live-pass requirement. The original blocker (wrapper returning `IRPModelElement`) was removed by PR #199: the mirrored test is now `test_owned_properties_via_wrapped_com_object`, which wraps `pkg.add_association(...)._com` in `IRPAssociationClass` explicitly and asserts `end1`/`end2` identity plus the `is_class` getter/setter round-trip on a real association class — no exception assertion or xfail. Windows live run 2026-11-29 on a freshly launched Rhapsody 10.03 (`--rhapsody-hidden-ui`): `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_association_class.py --rhapsody-hidden-ui -q -o addopts=` → **1 passed** in 28.59s, 0 failed / 0 skipped / 0 xfail.
- [x] ⑥ §6 — per-class requirement entry documents the three property-shaped owned members and the `add_association` fixture; Last Changed 2026-11-24.
- [x] ⑦ §7 — anchor + API reference with `end1`, `end2`, `is_class`; `verify_sync.py IRPAssociationClass` exits 0.
- [x] ⑧ §8 — report regenerated with `python scripts/validate_model_api.py IRPAssociationClass --source authority --path docs/reports` (0 actionable); getter matrix/diff regenerated by script (3 manually-mapped rows restored). `verify_sync.py IRPAssociationClass --strict-getters` green; skill harness 90 passed; full unit suite 2199 passed; focused coverage 20 statements / 0 branches, 100.00%; integration collection 3 tests; ruff/black/mypy clean. Row stays open only for the §5 live blocker above.
- [x] ⑧ §8 (re-run 2026-11-29, current main `7e91f71`, macOS) — validator 0 actionable; `verify_sync.py IRPAssociationClass --strict-getters` green; focused unit 6 passed, coverage 20 statements / 0 branches, 100.00%; skill harness 90 passed; full unit suite 2370 passed; integration collection 1 test (macOS: collection-only). At-a-glance reconciled to 7/8; row open for the Windows live run of the replaced §5 test.
- [x] ⑧ §8 (re-run 2026-11-29, branch `feature/classifiers-api-sync`, Windows) — `validate_interface.py IRPAssociationClass --source authority`: 3 MATCH, no actionable deviations; `verify_sync.py IRPAssociationClass --strict-getters` green. Focused unit 6 passed → 20 statements, 0 branches, 0 missing/partial, 100.00%; skill harness 90 passed; full unit suite 2422 passed; live integration 1 passed / 0 failed / 0 skipped. No wrapper, unit, integration, requirement, RST, or report changes were needed — this run closes §5 only. Row archived.

</details>

<details>
<summary><code>irp_operation_remediation</code> · IRPOperation · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** live §5 closeout passed on Windows; all eight steps archived.
- **Baseline:** 15 property-shaped members; integration test asserts AttributeError for get_flowchart.
- [x] ① §1 — 21-member checklist rendered in the 2026-11-24 sync report; getter matrix rows for `body`, `flowchart`, `initializer`, `returns`, `visibility`, all flags, and the documented-unavailable server-diagram method.
- [x] ② §2
- [x] ③ §3 — report regenerated — 20 MATCH, 0 actionable, 1 `UNAVAILABLE_DOCUMENTED` (`update_contained_diagrams_on_server`); `get_flowchart` is now the `flowchart` pywin32 property with a real `create_auto_flow_chart` fixture; no exception assertion remains.
- [x] ④ §4 — focused unit 28 passed, 96 statements / 0 branches, 100.00%; full unit 2164 passed.
- [x] ⑤ §5 — `test_flowchart_getters` creates an operation, generates a real flowchart, asserts the getter returns it and `delete_flowchart` succeeds; `update_contained_diagrams_on_server` stub asserted in the mirrored integration file. Windows live run 2026-11-29 on a freshly launched Rhapsody 10.03 (`--rhapsody-hidden-ui`): `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_operation.py --rhapsody-hidden-ui -q -o addopts=` → **12 passed** in 44.56s, 0 failed / 0 skipped / 0 xfail. No exception assertions other than the one JavaDoc-defined, pywin32-absent `update_contained_diagrams_on_server` stub.
- [x] ⑥ §6 — `SWR_ELEM_00006` description corrected to the `UNAVAILABLE_DOCUMENTED` `NotImplementedError` stub (was stale `PYWIN32_MEMBER_MISSING` direct-call text); Last Changed 2026-11-24.
- [x] ⑦ §7 — anchor `.. _rhapsody-java-interface-IRPOperation:` plus 15 `autoproperty` and 6 `automethod` directives; `verify_sync.py IRPOperation` exits 0.
- [x] ⑧ §8 — report regenerated with `python scripts/validate_model_api.py IRPOperation --source authority --path docs/reports` (0 actionable); getter matrix/diff regenerated by script (14 manually-mapped rows restored). `verify_sync.py IRPOperation --strict-getters` green; skill harness 90 passed; full unit suite 2199 passed; focused coverage 96 statements / 0 branches, 100.00%; integration collection 18 tests; ruff/black/mypy clean. Row stays open only for the §5 Windows live-integration closeout.
- [x] ⑧ §8 (re-run 2026-11-29, current main `7e91f71`, macOS) — validator 0 actionable; `verify_sync.py IRPOperation --strict-getters` green with one advisory inherited-member note (`test_irp_operation.py:191` asserts the inherited `arguments` getter after `delete_argument` — the own-member `delete_argument` call is exercised, the deletion is observable only through the inherited collection); focused unit 28 passed, coverage 96 statements / 0 branches, 100.00%; skill harness 90 passed; full unit suite 2370 passed; integration collection 12 tests after the PR #199 suite consolidation (macOS: collection-only). At-a-glance reconciled to 7/8; row open for the Windows live closeout.
- [x] ⑧ §8 (re-run 2026-11-29, branch `feature/classifiers-api-sync`, Windows) — `validate_interface.py IRPOperation --source authority`: no actionable deviations (1 `UNAVAILABLE_DOCUMENTED` stub); `verify_sync.py IRPOperation --strict-getters` green (1 advisory inherited-member note). Focused unit 28 passed → 96 statements, 12 branches, 0 missing/partial, 100.00%; skill harness 90 passed; full unit suite 2422 passed; live integration 12 passed / 0 failed / 0 skipped. No wrapper, unit, integration, requirement, RST, or report changes were needed — this run closes §5 only. Row archived.

</details>

<details>
<summary><code>irp_class_remediation</code> · IRPClass · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** live §5 closeout passed on Windows; all eight steps archived.
- **Baseline:** property shape already conforms; 2 integration tests assert RhapsodyRuntimeException.
- [x] ① §1 — 26 Python members rendered in the 2026-11-24 sync report; getter matrix rows for `attributes`, `operations`, `nested_classifiers`, `interface_items`, `ports`, `relations`, all collection/identity getters with real created children and package cleanup.
- [x] ② §2
- [x] ③ §3 — report regenerated — 0 actionable, 2 `UNAVAILABLE_DOCUMENTED` (`add_event_reception_with_event`, `update_contained_diagrams_on_server`), both JavaDoc-present / pywin32-absent stubs asserted at both layers; no `RhapsodyRuntimeException` assertion remains in the mirrored integration file.
- [x] ④ §4 — focused unit 34 passed, 77 statements / 0 branches, 100.00%; full unit 2164 passed.
- [x] ⑤ §5 — all integration cases use authentic created classes/packages and assert real outcomes; no exception assertions remain. Windows live run 2026-11-29 on a freshly launched Rhapsody 10.03 (`--rhapsody-hidden-ui`): `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_class.py --rhapsody-hidden-ui -q -o addopts=` → **19 passed** in 28.60s, 0 failed / 0 skipped / 0 xfail. The only `pytest.raises` assertions are the two JavaDoc-defined, pywin32-absent stubs (`add_event_reception_with_event`, `update_contained_diagrams_on_server`). ~~Open data item: OSLC members in `documented_unavailable`~~ — resolved (catalog exposes `createOSLCLink`/`deleteOSLCLink`/`getOSLCLinks`, `documented_unavailable` carries no OSLC entries).
- [x] ⑥ §6 — per-class requirement entry documents the owned members and the two documented-unavailable stubs; Last Changed 2026-11-24.
- [x] ⑦ §7 — anchor + API reference covering all 26 public members; `verify_sync.py IRPClass` exits 0.
- [x] ⑧ §8 — report regenerated with `python scripts/validate_model_api.py IRPClass --source authority --path docs/reports` (0 actionable; 2 documented-unavailable stubs); stale OSLC `documented_unavailable` entries removed from the authority because the catalog exposes them and `IRPModelElement` supplies exact inherited bindings. Getter matrix/diff regenerated by script (3 manually-mapped rows restored). `verify_sync.py IRPClass --strict-getters` green; skill harness 90 passed; full unit suite 2199 passed; focused coverage 77 statements / 0 branches, 100.00%; integration collection 19 tests; ruff/black/mypy clean. Row stays open only for the §5 Windows live-integration closeout.
- [x] ⑧ §8 (re-run 2026-11-29, current main `7e91f71`, macOS) — validator 0 actionable; OSLC catalog cleanup re-verified in `pywin32_authority.json` (no OSLC rows in `documented_unavailable`; `createOSLCLink`/`deleteOSLCLink`/`getOSLCLinks` present in the IRPClass catalog); `verify_sync.py IRPClass --strict-getters` green with two advisory inherited-member notes (`test_irp_class.py:246/:248` observe `delete_class` via the inherited `find_nested_classifier`); focused unit 34 passed, coverage 77 statements / 0 branches, 100.00%; skill harness 90 passed; full unit suite 2370 passed; integration collection 19 tests (macOS: collection-only). At-a-glance reconciled to 7/8; row open for the Windows live closeout.
- [x] ⑧ §8 (re-run 2026-11-29, branch `feature/classifiers-api-sync`, Windows) — `validate_interface.py IRPClass --source authority`: no actionable deviations (2 `UNAVAILABLE_DOCUMENTED` stubs); `verify_sync.py IRPClass --strict-getters` green (4 advisory inherited-member notes only). Focused unit 34 passed with `PYTHONPATH=src python -m pytest tests/unit/models/com/telelogic/rhapsody/core/test_irp_class.py --cov=rhapsody_cli.models.com.telelogic.rhapsody.core.irp_class --cov-report=term-missing -q -o addopts=` → 77 statements, 38 branches, 0 missing/partial, 100.00%; skill harness 90 passed; full unit suite 2422 passed; live integration 19 passed / 0 failed / 0 skipped. No wrapper, unit, integration, requirement, RST, or report changes were needed — this run closes §5 only. Row archived.

</details>

<details>
<summary><code>irp_use_case_remediation</code> · IRPUseCase · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-29):** all non-skipped live tests and all gates pass; `entry_points` remains a recorded P0 blocker (no documented add API), so the class is complete with deviation, not archived.
- **Baseline:** 4 property-shape conversions; 3 integration tests assert TypeError; two JavaDoc-only methods already have unavailable stubs.
- [x] ① §1 — 15-member checklist rendered in the 2026-11-24 sync report; getter matrix rows for `extension_points`, `entry_points`, `describing_diagrams`, `is_behavior_overriden` with real created use cases/generalizations, identity assertions, mirrored test path, and package cleanup.
- [x] ② §2
- [x] ③ §3 — JavaDoc shows `findEntryPoint/findExtensionPoint(IRPGeneralization gen) -> String` and pywin32 declares a `com` parameter; wrapper now unwraps `gen._com` and returns `str`; report regenerated — 0 actionable, 2 `UNAVAILABLE_DOCUMENTED`; no `TypeError` assertion remains.
- [x] ④ §4 — focused unit 22 passed, 39 statements / 0 branches, 100.00%; both find-method unit cases assert the COM object argument and string result; full unit 2164 passed.
- [x] ⑤ §5 — mirrored integration file builds a real `IRPGeneralization` from two classes for both find cases and asserts the documented `str` outcome; entry/extension point cases use unique authentic names. Windows live run 2026-11-29 on a freshly launched Rhapsody 10.03 (`--rhapsody-hidden-ui`): `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_use_case.py --rhapsody-hidden-ui -q -o addopts=` → **9 passed** in 28.12s, 0 failed / 0 skipped / 0 xfail. The only `pytest.raises` assertions are the three JavaDoc-defined, pywin32-absent stubs. **Getter-matrix repair (2026-11-29):** the PR #199 suite consolidation replaced the duplicated use-case tests with merged ones but the matrix rows still referenced the deleted names (`test_describing_diagrams`, `test_extension_points`); `--strict-getters` caught the dangling references and the section now maps `describing_diagrams`/`extension_points` to `test_describing_diagram_add_get_delete`/`test_extension_point_add_get_delete` and `is_behavior_overriden` to the stub test. **Open member-level deviation:** `entry_points` has no documented add API anywhere in `docs/java_api/` (only `getEntryPoints` / `deleteEntryPoint` on `IRPUseCase`), so its populated getter cannot be built; the P0 blocker row in `docs/reports/sync-todo/index.md` stays open. No skip or fake fixture was substituted.
- [x] ⑥ §6 — `SWR_ELEM_00012` now records the corrected `IRPGeneralization`/`String` contract for both find methods; Last Changed 2026-11-24.
- [x] ⑦ §7 — anchor + `automethod` entries for all 15 public members; `verify_sync.py IRPUseCase` exits 0.
- [x] ⑧ §8 — report regenerated with `python scripts/validate_model_api.py IRPUseCase --source authority --path docs/reports` (0 actionable); getter matrix/diff regenerated by script. `verify_sync.py IRPUseCase --strict-getters` green (`entry_points` MISSING is a recorded P0 blocker); skill harness 90 passed; full unit suite 2199 passed; focused coverage 39 statements / 0 branches, 100.00%; integration collection 15 tests; ruff/black/mypy clean. Row stays open only for the §5 Windows live-integration closeout.
- [x] ⑧ §8 (re-run 2026-11-29, current main `7e91f71`, macOS) — validator 0 actionable; getter matrix regenerated and repaired for the PR #199 renames; `verify_sync.py IRPUseCase --strict-getters` green (`entry_points` MISSING stays a recorded P0 blocker); focused unit 22 passed, coverage 39 statements / 0 branches, 100.00%; skill harness 90 passed; full unit suite 2370 passed; integration collection 9 tests after the PR #199 consolidation (macOS: collection-only). At-a-glance reconciled to 7/8; row open for the Windows live closeout.
- [x] ⑧ §8 (re-run 2026-11-29, branch `feature/classifiers-api-sync`, Windows) — `validate_interface.py IRPUseCase --source authority`: no actionable deviations; `verify_sync.py IRPUseCase --strict-getters` green (`entry_points` MISSING recorded in the P0 table). Focused unit 22 passed → 39 statements, 16 branches, 0 missing/partial, 100.00%; skill harness 90 passed; full unit suite 2422 passed; live integration 9 passed / 0 failed / 0 skipped. No wrapper, unit, integration, requirement, RST, or report changes were needed. Row marked `⚠️ complete with deviation` on the sole `entry_points` blocker; the P0 row and linked issue stay open.

</details>

<details>
<summary><code>irp_interface_item_remediation</code> · IRPInterfaceItem · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived.
- **Baseline:** JavaDoc and report declare `com.telelogic.rhapsody.core`; seven owned members, zero validator deviations. Existing canonical wrapper/tests/exports verified.
- [x] ① §1 — member checklist published; both getter matrix rows include fixture, relationship, identity/value assertion, test, and package cleanup.
- [x] ② §2 — canonical wrapper, mirrored tests, imports/exports, and registration verified; report package agrees with JavaDoc.
- [x] ③ §3 — all seven owned members reconciled and matched. Live COM showed `addArgumentBeforePosition` expects zero-based position although JavaDoc specifies 1-based; wrapper converts `pos - 1`. Report regenerated; no actionable deviations.
- [x] ④ §4 — unit test first failed on the position conversion, then passed after the minimal wrapper fix. Focused unit coverage: 100% statements and branches (25 statements, 10 branches); full unit suite: 2,172 passed.
- [x] ⑤ §5 — four live integration tests pass, including populated `arguments` identity, exact operation/signature values, insertion order, and positive/negative signature matching. Fixtures delete their test packages; no exception assertions, skips, or xfails. Full integration suite: 449 passed.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_interface_item.md` updated with JavaDoc class description and verified COM position conversion.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_interface_item.rst` corrected to JavaDoc description and complete canonical identity; all seven public members documented; page already present in `docs/api/elements.rst` toctree.
- [x] ⑧ §8 — report regenerated; `validate_interface.py`, `verify_sync.py`, and `--strict-getters` pass; sync self-tests 83 passed; `ruff`, `black`, and `mypy` clean; baseline → final counts: unit 2,171 → 2,172 passed, integration 449 → 449 passed. Integration exception-catch list: none. Commit is recorded by the commit that archives this row.
- Members: `addArgument(String)` matched; `addArgumentBeforePosition(String, int)` matched with documented 1-based → COM 0-based conversion; `getArguments()` → `arguments` matched/property; `getSignature()` → `signature` matched/property; `getSignatureNoArgNames()` matched; `getSignatureNoArgTypes()` matched; `matchOnSignature(IRPInterfaceItem)` matched.

</details>

<details>
<summary><code>irp_classifier_api_report</code> · IRPClassifier · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived. Duplicate remediation row for IRPClassifier preserved in this file.
- **Note:** 3 method-shaped (`getAttributesIncludingBases`, `getInterfaceItemsIncludingBases`, `getRelationsIncludingBases`), rest property-shaped.
- [x] ① §1
- [x] ② §2
- [x] ③ §3 — baseline `validate_interface.py IRPClassifier --source authority`; reconcile every owned member; one pywin32 member per call; catalog-absent sites = blockers
- [x] ④ §4
- [x] ⑤ §5 — add/update integration coverage for owned behavior (mirrored test path); Windows = live run, macOS = collection-only noted
- [x] ⑥ §6
- [x] ⑦ §7 — class RST page `docs/api/com/telelogic/rhapsody/core/<snake_case>.rst` (anchor `.. _rhapsody-java-interface-IRPClassifier:` + deviation list-table)
- [x] ⑧ §8 — `validate_interface.py` + `verify_sync.py` + skill self-tests + full unit suite + ruff/black/mypy (Windows: live integration); render the sync-report checklist

</details>

<details>
<summary><code>irp_operation_api_report</code> · IRPOperation · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived. Duplicate remediation row for IRPOperation preserved in this file.
- **Note:** 3 method-shaped (`setReturnTypeDeclaration`, `getReturnTypeDeclaration`, `getImplementationSignature`); `isAbstract`/`isStatic`/`isVirtual` are IRPOperation **properties** (arg2 wins — unlike IRPClass's method-exposed `getIsFinal`); `operation_action.py` facade stays untouched.
- [x] ① §1
- [x] ② §2
- [x] ③ §3 — baseline `validate_interface.py IRPOperation --source authority`; reconcile every owned member; one pywin32 member per call; catalog-absent sites = blockers
- [x] ④ §4
- [x] ⑤ §5 — add/update integration coverage for owned behavior (mirrored test path); Windows = live run, macOS = collection-only noted
- [x] ⑥ §6
- [x] ⑦ §7 — class RST page `docs/api/com/telelogic/rhapsody/core/<snake_case>.rst` (anchor `.. _rhapsody-java-interface-IRPOperation:` + deviation list-table)
- [x] ⑧ §8 — `validate_interface.py` + `verify_sync.py` + skill self-tests + full unit suite + ruff/black/mypy (Windows: live integration); render the sync-report checklist

</details>

<details>
<summary><code>irp_association_class_api_report</code> · IRPAssociationClass · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived. Duplicate remediation row for IRPAssociationClass preserved in this file.
- **Note:** integration-test ownership rules apply — assert only `get_end1`/`get_end2`/`get_is_class`/`set_is_class`.
- [x] ① §1
- [x] ② §2
- [x] ③ §3 — baseline `validate_interface.py IRPAssociationClass --source authority`; reconcile every owned member; one pywin32 member per call; catalog-absent sites = blockers
- [x] ④ §4
- [x] ⑤ §5 — add/update integration coverage for owned behavior only (own-method assertions; mirrored test path); Windows = live run, macOS = collection-only noted
- [x] ⑥ §6
- [x] ⑦ §7 — class RST page `docs/api/com/telelogic/rhapsody/core/<snake_case>.rst` (anchor `.. _rhapsody-java-interface-IRPAssociationClass:` + deviation list-table)
- [x] ⑧ §8 — `validate_interface.py` + `verify_sync.py` + skill self-tests + full unit suite + ruff/black/mypy (Windows: live integration); render the sync-report checklist

</details>

<details>
<summary><code>irp_interface_item_api_report</code> · IRPInterfaceItem · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived.
- **Note:** 2 method-shaped (`getSignatureNoArgNames`, `getSignatureNoArgTypes`).
- [x] ① §1
- [x] ② §2
- [x] ③ §3 — baseline `validate_interface.py IRPInterfaceItem --source authority`; reconcile every owned member; one pywin32 member per call; catalog-absent sites = blockers
- [x] ④ §4
- [x] ⑤ §5 — add/update integration coverage for owned behavior (mirrored test path); Windows = live run, macOS = collection-only noted
- [x] ⑥ §6
- [x] ⑦ §7 — class RST page `docs/api/com/telelogic/rhapsody/core/<snake_case>.rst` (anchor `.. _rhapsody-java-interface-IRPInterfaceItem:` + deviation list-table)
- [x] ⑧ §8 — `validate_interface.py` + `verify_sync.py` + skill self-tests + full unit suite + ruff/black/mypy (Windows: live integration); render the sync-report checklist

</details>

<details>
<summary><code>irp_usecase_api_report</code> · IRPUseCase · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived. Duplicate remediation row for IRPUseCase preserved in this file.
- **Note:** RPExtensionPoint lives in the same module with 0 legacy sites.
- [x] ① §1
- [x] ② §2
- [x] ③ §3 — baseline `validate_interface.py IRPUseCase --source authority`; reconcile every owned member; one pywin32 member per call; catalog-absent sites = blockers
- [x] ④ §4
- [x] ⑤ §5 — add/update integration coverage for owned behavior (mirrored test path); Windows = live run, macOS = collection-only noted
- [x] ⑥ §6
- [x] ⑦ §7 — class RST page `docs/api/com/telelogic/rhapsody/core/<snake_case>.rst` (anchor `.. _rhapsody-java-interface-IRPUseCase:` + deviation list-table)
- [x] ⑧ §8 — `validate_interface.py` + `verify_sync.py` + skill self-tests + full unit suite + ruff/black/mypy (Windows: live integration); render the sync-report checklist

</details>
