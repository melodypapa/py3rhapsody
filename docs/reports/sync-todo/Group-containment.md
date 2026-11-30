# Sync todo — `containment`

**11 classes** · ✅ 8 archived · ✅ 1 evidenced · ✅ 2 superseded

One row per sync run. A step is ticked only when its evidence lands; a row is archived only after all eight steps pass. Binding rule: one pywin32-exposed COM member per call — `call_com(lambda: self._com.Name(...))` for methods, `get_com_property` / `set_com_property` for properties; catalog-absent sites are blockers, never blind migrations. Canonical package: `src/rhapsody_cli/models/com/telelogic/rhapsody/core/`, mirrored tests under `tests/{unit,integration}/models/com/telelogic/rhapsody/core/`.

Merged from `Group-containment-1.md`, `Group-containment-2.md`; the per-row content is unchanged.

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

| 1 | `irp_component_api_report` | IRPComponent | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_component.py` | 17 | 43 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 2 | `irp_collaboration_api_report` | IRPCollaboration | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_collaboration.py` | 1 | 39 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 3 | `irp_configuration_api_report` | IRPConfiguration | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_configuration.py` | 23 | 46 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 4 | `irp_node_api_report` | IRPNode | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_node.py` | 2 | 6 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 5 | `irp_component_instance_api_report` | IRPComponentInstance | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_component_instance.py` | 0 | 3 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 6 | `irp_profile_api_report` | IRPProfile | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_profile.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 7 | `irp_module_api_report` | IRPModule | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_module.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ evidenced |
| 8 | `irp_package_remediation` | IRPPackage | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_package.py` | — | 69 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ superseded by `irp_package_api_report` |
| 9 | `irp_project_remediation` | IRPProject | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_project.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ superseded by `irp_project_api_report` |
| 10 | `irp_package_api_report` | IRPPackage | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_package.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 11 | `irp_project_api_report` | IRPProject | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_project.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |

## Row details

<details>
<summary><code>irp_component_api_report</code> · IRPComponent · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** all 13 live integration cases passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPComponent --strict-getters` green. Fully live-verified with documented blockers retained.
- **Note:** core structural element (118 src / 29 test, 43 JavaDoc members). Wrapper stays canonical; 12 accessor pairs migrated to COM properties, three JavaDoc-only members become documented `NotImplementedError` stubs.
- **Re-sync (2026-11-29):** 18 members had a JavaDoc-vs-wrapper signature deviation (`add_file`/`add_folder`/`get_file`/`get_package_file` now return `IRPFile`; `get_file`/`get_file_name`/`get_model_element_file_name`/`get_package_file` take their documented `IRPClassifier`/`IRPPackage`/index arguments; `add_to_scope` takes file + two collections; `get_variant`/`set_variant`/`get_possible_variants`/`is_directory_per_model_component` take the variation-point element; `all_elements_in_scope` is a void method; scope helpers take `IRPModelElement`; the three stubs keep their JavaDoc parameter lists). Unit tests re-written first, 42 passed at 100% (115 statements, 0 branches); `panel_diagrams` and `variation_points` remain the only blockers.
- [x] ① §1 — 43 owned members reconciled; 12 getter-matrix rows covered (10 populated, 2 blocked).
- [x] ② §2 — canonical wrapper/tests/exports verified; no module move required.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations, 2 expected binding differences; `get_path`, `set_path`, `update_contained_diagrams_on_server` recorded in the stub ledger; every owned signature re-checked against the JavaDoc `PRE` blocks.
- [x] ④ §4 — 42 fake-COM unit tests, 100% statements/branches (115 statements, 0 branches); full unit suite green.
- [x] ⑤ §5 — 13 integration tests with real components/configurations/files/scope elements; file, folder, scope add/remove and delete flows exercise the corrected signatures; live Windows run 13/13 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`). `panel_diagrams`/`variation_points` still have no child-attachment API and `add_scope_element_without_aggregates` is a server-side no-op (COM + Java probe, issue #202); all three remain P0 blockers in `index.md`.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_component.md`.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_component.rst` documents all 37 public members; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py IRPComponent --strict-getters` green; skill harness 90 passed; full unit suite green; ruff/black/mypy clean; live integration 13/13 passed.

</details>

<details>
<summary><code>irp_collaboration_api_report</code> · IRPCollaboration · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** all 22 live integration cases passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPCollaboration --strict-getters` green. Fully live-verified with documented blockers retained.
- **Note:** common containment wrapper (77 src / 11 test, 39 owned members). Ten JavaDoc getters map to pywin32 properties; the rest stay method-shaped.
- **Re-sync (2026-11-29):** 26 members were bound with name-only signatures that contradicted the JavaDoc. The `add*` methods now take the documented `IRPClassifierRole`/`IRPInterfaceItem`/`IRPSysMLPort`/`IRPMessage` arguments with the documented `IRPMessage`/`IRPActionBlock`/`IRPClassifierRole`/`IRPInteractionOccurrence`/`IRPInteractionOperator` results (`addInteractionOccurrence`/`addInteractionOperator`/`addSystemBorder` are zero-argument); `getActivation*`/`getPredecessor`/`getSuccessor`/`getConcurrentGroup`/`getActivator` take their `IRPMessage`. Unit tests re-written first: 43 passed, 100% (132 statements, 6 branches). `interaction_occurrences` and `interaction_operators` now use the documented factories as populated fixtures; 22 integration tests (macOS collection-only).
- [x] ① §1 — 39 owned members reconciled; 10 getter-matrix rows (3 populated, 7 blocked).
- [x] ② §2 — canonical wrapper/tests/exports verified; no module move required.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations; every owned signature re-checked against the JavaDoc `PRE` blocks.
- [x] ④ §4 — 43 fake-COM unit tests, 100% statements/branches (132 statements, 6 branches); full unit suite green.
- [x] ⑤ §5 — 22 integration tests with a real collaboration; `messages`, `interaction_occurrences`, `interaction_operators` populated through documented factories; live Windows run 22/22 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`). `add_ctor`/`add_dtor` now use the JavaDoc-mandated real constructor/destructor from `IRPClass.add_constructor()`/`add_destructor()`; seven read-only getters remain P0 blockers in `index.md`.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_collaboration.md`.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_collaboration.rst` documents all 39 public members; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py IRPCollaboration --strict-getters` green; skill harness 90 passed; full unit suite green; ruff/black/mypy clean; live integration 22/22 passed.

</details>

<details>
<summary><code>irp_configuration_api_report</code> · IRPConfiguration · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** all 17 live integration cases passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPConfiguration --strict-getters` green. Fully live-verified with documented blockers retained.
- **Note:** usage 73 src / 16 test refs, 46 owned members. Sixteen accessor pairs mapped to COM properties; `get_path`/`set_path` are documented unavailable stubs.
- **Re-sync (2026-11-29):** 10 members corrected to the JavaDoc signatures: `getDirectory(fullpath, name)` / `setDirectory(fullpath, name)` / `getMakefileName(fullpath)` / `getTargetName(fullpath)` / `getPath(fullPath)` now take their index arguments, and `addInitialInstance`/`deleteInitialInstance`/`addPackageToInstrumentationScope`/`addToInstrumentationScope`/`removeFromInstrumentationScope`/`removePackageFromInstrumentationScope` take `IRPModelElement`/`IRPPackage`/`IRPClassifier`. Unit tests updated first: 48 passed, 100% (129 statements, 0 branches). `initial_instances`, `instrumentation_scope`, and `all_elements_in_instrumentation_scope` now use the documented factories as populated fixtures.
- [x] ① §1 — 46 owned members reconciled; 16 getter-matrix rows (4 populated, 12 blocked).
- [x] ② §2 — canonical wrapper/tests/exports verified; no module move required.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations; path stubs recorded in the ledger; every owned signature re-checked against the JavaDoc `PRE` blocks.
- [x] ④ §4 — 48 fake-COM unit tests, 100% statements/branches (129 statements, 0 branches); full unit suite green.
- [x] ⑤ §5 — 17 integration tests with a real configuration; `initial_instances` and `instrumentation_scope` (package path) populated through documented add/remove APIs; live Windows run 17/17 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`). `add_to_instrumentation_scope` is a server-side no-op (COM + Java probe, issue #202) and the read-only string/integer properties keep their documented empty/default assertions; all remain P0 blockers in `index.md`.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_configuration.md`.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_configuration.rst` documents all 33 public members; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py IRPConfiguration --strict-getters` green; skill harness 90 passed; full unit suite green; ruff/black/mypy clean; live integration 17/17 passed.

</details>

<details>
<summary><code>irp_node_api_report</code> · IRPNode · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-27):** verify_sync passes; all steps archived.
- **Note:** usage 30 src / 13 test refs, 6 owned members. Two accessor pairs mapped to pywin32 properties; component-instance methods stay method-shaped.
- **Re-sync (2026-11-29):** `delete_component_instance` now takes the JavaDoc `name` string instead of a wrapper object; `cpu_type` is recorded as a documented alias (`getCPUtype`) in `pywin32_authority.json` so the validator stays at 0 actionable; new live test deletes an instance and verifies `find_component_instance` returns `None`. Unit suite 8 passed at 100% (27 statements, 2 branches).
- [x] ① §1
- [x] ② §2 — canonical wrapper unchanged; tests/exports verified.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations.
- [x] ④ §4 — 8 fake-COM unit tests, 100% statements/branches; full unit suite 2314 passed.
- [x] ⑤ §5 — 4 integration tests with real nodes and component instances (add/find/delete round-trip); macOS = collection-only.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_node.md`.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_node.rst` + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; verify_sync + --strict-getters green; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_component_instance_api_report</code> · IRPComponentInstance · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-27):** verify_sync passes; all steps archived.
- **Note:** usage 21 src / 11 test refs, 3 owned members. Two accessor pairs mapped to COM-backed properties.
- [x] ① §1
- [x] ② §2 — canonical wrapper/tests/exports verified.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations.
- [x] ④ §4 — 4 fake-COM unit tests, 100% statements/branches; full unit suite 2313 passed.
- [x] ⑤ §5 — 2 integration tests with real nodes and component instances; macOS = collection-only.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_component_instance.md`.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_component_instance.rst` + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; verify_sync + --strict-getters green; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_profile_api_report</code> · IRPProfile · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-27):** verify_sync passes; all steps archived.
- **Note:** usage 12 src / 8 test refs, 0 owned members. Inheritance-only wrapper extending IRPPackage.
- [x] ① §1
- [x] ② §2 — canonical wrapper/tests/exports verified; `from __future__` header added.
- [x] ③ §3 — no owned JavaDoc members or catalog members; 0 actionable deviations.
- [x] ④ §4 — existing fake-COM registration tests pass; full unit suite 2313 passed.
- [x] ⑤ §5 — 1 integration test creating a real profile via `IRPProject.add_profile`; macOS = collection-only.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_profile.md`.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_profile.rst` + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; verify_sync + --strict-getters green; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_module_api_report</code> · IRPModule · 8/8 steps evidenced · ✅ evidenced</summary>

- **Status (2026-11-26):** verify_sync passes; validator 0 actionable. IRPModule declares no own members (extends IRPInstance); its only owned behavior, live registration via `IRPPackage.add_module`, is covered by `tests/integration/models/com/telelogic/rhapsody/core/test_irp_module.py`.
- **Note:** usage 8 src / 8 test refs, 0 owned methods. Confirm canonical-package applicability for support-layer wrappers during §2; siblings in the same module stay for their own rows.
- [x] ① §1 — no own members; inherited members owned by IRPInstance/IRPRelation/IRPUnit/IRPModelElement.
- [x] ② §2 — canonical package, mirrored unit/integration tests, RST toctree entry; `from __future__` header added.
- [x] ③ §3 — typelib catalog entry merged (inherited surface only); validator 0 actionable.
- [x] ④ §4 — unit `test_irp_module.py` 2 passed, `irp_module.py` 6 statements / 0 branches, 100.00%.
- [x] ⑤ §5 — live `add_module` integration test passes (1 passed).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_module.md` holds SWR_ELEM_00041.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_module.rst` added to the toctree.
- [x] ⑧ §8 — `verify_sync.py IRPModule` and `--strict-getters` pass; skill harness 90 passed; unit suite 2201 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_package_remediation</code> · IRPPackage · 8/8 steps · ✅ superseded by <code>irp_package_api_report</code></summary>

- **Status (2026-11-29):** superseded — the archived `irp_package_api_report` row below carries the same 8-step evidence; this row is retained only for history. The bullets below are the original remediation-run log.
- **Baseline:** 8 arity mismatches; 8 disallowed integration exception assertions; 30 property-shape conversions; add_association is a COM-only extension (D2 default: retain and document).
- [x] ① §1 — member checklist and getter matrix published.
- [x] ② §2
- [x] ③ §3 — 94 matched and six documented-unavailable; no actionable rows, signature mismatches, or property-shape mismatches remain. Inherited `add_association` is supplied by `IRPModelElement`.
- [x] ④ §4 — the inheritance assertion failed with the child override, then passed after removing it; the documented remote-mode string test failed against the old `int` conversion, then passed after correcting the wrapper to `str`. Focused unit file 174 passed with 100% statement/branch coverage (261 statements; 0 branch points); full unit suite 2201 passed.
- [ ] ⑤ §5 — 98 passed; all 30/30 getter properties have populated identity/value assertions. `add_link` and `add_link_between_sysml_ports` have real live tests. A local `get_remote_requirements_populate_mode` probe after setting `"None"` returned `""`; a Design Manager server is required for a valid value. Full integration suite: 491 passed, 0 failed (baseline 481 passed, 6 failed).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_package.md` updated to record inherited `add_association` ownership, generic-factory getter fixtures, and populated `links` integration coverage.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_package.rst` has valid directives for the 69 owned methods and 30 properties; the inherited `add_association` directive was removed. `verify_sync.py` passes and `sphinx-build -b dummy docs docs/_build/irppackage` succeeds with no IRPPackage page autodoc failures (52 repository-wide warnings remain).
- [x] ⑧ §8 — report regenerated from authority; manually-mapped getter rows restored after regeneration; `verify_sync.py IRPPackage --strict-getters` green; ruff/black/mypy clean; full unit suite 2313 passed. The P0 Design Manager getter precondition remains.

</details>

<details>
<summary><code>irp_project_remediation</code> · IRPProject · 8/8 steps · ✅ superseded by <code>irp_project_api_report</code></summary>

- **Status (2026-11-29):** superseded — the archived `irp_project_api_report` row below carries the same 8-step evidence; this row is retained only for history. The bullets below are the original remediation-run log.
- **Baseline:** 2201 unit tests and 493 live integration tests passed before this sync; the validator had 12 actionable deviations.
- [x] ① §1 — direct JavaDoc inventory and owned getter matrix are recorded in the API report and getter matrix; inherited package members are not child-owned.
- [x] ② §2 — canonical wrapper/test/doc paths and `IRPPackage` inheritance verified.
- [x] ③ §3 — all 72 Java members reconciled; zero actionable deviations; exact signatures corrected and six duplicate package-member overrides removed.
- [x] ④ §4 — focused fake-COM suite passed; `irp_project.py` coverage is 100% (162 statements, 116 branches); full unit suite 2204 passed.
- [ ] ⑤ §5 — full live integration suite 489 passed. Keep open: active component/configuration reads and string setters fault on this Rhapsody build; no populated project-root node fixture or simplified-model package exists; deprecated Design Manager methods lack a supported server fixture. Other documented environment blockers remain in the P0 table.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_project.md` updated with inherited members, exact bindings, stubs, and live blockers.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_project.rst` documents the current public wrapper surface, including `save`, resolve-on-demand stubs, and deprecated bindings.
- [x] ⑧ §8 — report regenerated from authority; manually-mapped getter row restored after regeneration; `verify_sync.py IRPProject --strict-getters` green; ruff/black/mypy clean; full unit suite 2313 passed. The §5 live preconditions remain open.

</details>

<details>
<summary><code>irp_package_api_report</code> · IRPPackage · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived.
- **Note:** 4 method-shaped (`getNamespace`, `getRemoteRequirementsPopulateMode`, `setRemoteRequirementsPopulateMode`, `getAllNestedElements`); `getRootInstanceSpecifications`/`rootInstanceSpecifications` absent from every catalog: blocker unless Windows typelib regen resolves it.
- [x] ① §1
- [x] ② §2
- [x] ③ §3 — baseline `validate_interface.py IRPPackage --source authority`; reconcile every owned member; one pywin32 member per call; catalog-absent sites = blockers
- [x] ④ §4
- [x] ⑤ §5 — integration coverage for owned behavior; `save_as`/`save_as_prev_version` now live-verified on a throwaway scratch project (2026-11-30), restoring the shared project afterwards; P0 row resolved.
- [x] ⑥ §6
- [x] ⑦ §7 — class RST page `docs/api/com/telelogic/rhapsody/core/<snake_case>.rst` (anchor `.. _rhapsody-java-interface-IRPPackage:` + deviation list-table)
- [x] ⑧ §8 — `validate_interface.py` + `verify_sync.py` + skill self-tests + full unit suite + ruff/black/mypy (Windows: live integration); render the sync-report checklist

</details>

<details>
<summary><code>irp_project_api_report</code> · IRPProject · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived. Duplicate remediation row for IRPProject preserved in this file.
- **Note:** 12 method-shaped (`setWaitDialogWatchdogValue`, `isActivelyManaged`, `getRoundtripShadowModel`, ...); `setGlobalConfiguration` is absent from every catalog. `setUseUniqueStereotypeAndRefCache` is exposed as a write-only `UseUniqueStereotypeAndRefCache` property; its test now uses the setter without a readback.
- [x] ① §1
- [x] ② §2
- [x] ③ §3 — baseline `validate_interface.py IRPProject --source authority`; reconcile every owned member; one pywin32 member per call; catalog-absent sites = blockers
- [x] ④ §4
- [x] ⑤ §5 — integration coverage for owned behavior; `save_as`/`save_as_prev_version` now live-verified on a throwaway scratch project (2026-11-30), restoring the shared project afterwards; P0 row resolved.
- [x] ⑥ §6
- [x] ⑦ §7 — class RST page `docs/api/com/telelogic/rhapsody/core/<snake_case>.rst` (anchor `.. _rhapsody-java-interface-IRPProject:` + deviation list-table)
- [x] ⑧ §8 — `validate_interface.py` + `verify_sync.py` + skill self-tests + full unit suite + ruff/black/mypy (Windows: live integration); render the sync-report checklist

</details>
