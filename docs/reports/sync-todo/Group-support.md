# Sync todo — `support`

**27 classes** · ✅ 8 archived · ⬜ 19 open (API synced; §5 blocked on no live fixture)

One row per sync run. A step is ticked only when its evidence lands; a row is archived only after all eight steps pass. Binding rule: one pywin32-exposed COM member per call — `call_com(lambda: self._com.Name(...))` for methods, `get_com_property` / `set_com_property` for properties; catalog-absent sites are blockers, never blind migrations. Canonical package: `src/rhapsody_cli/models/com/telelogic/rhapsody/core/`, mirrored tests under `tests/{unit,integration}/models/com/telelogic/rhapsody/core/`.

Merged from `Group-support-1.md`, `Group-support-2.md`, `Group-support-3.md`; the per-row content is unchanged.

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
| 1 | `irp_search_query_api_report` | IRPSearchQuery | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_search_query.py` | 31 | 56 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 2 | `irp_file_api_report` | IRPFile | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_file.py` | 6 | 14 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 3 | `irp_internal_oem_plugin_api_report` | IRPInternalOEMPlugin | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_internal_oem_plugin.py` | 1 | 14 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 4 | `irp_selection_api_report` | IRPSelection | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_selection.py` | 0 | 9 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 5 | `irp_diag_synth_api_api_report` | IRPDiagSynthAPI | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_diag_synth_api.py` | 0 | 8 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 6 | `irp_plug_in_window_api_report` | IRPPlugInWindow | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_plug_in_window.py` | 6 | 9 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 7 | `irp_search_manager_api_report` | IRPSearchManager | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_search_manager.py` | 0 | 5 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 8 | `ir_pow_pane_mgr_api_report` | IRPowPaneMgr | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/ir_pow_pane_mgr.py` | 0 | 5 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 9 | `irp_external_ide_registry_api_report` | IRPExternalIDERegistry | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_external_ide_registry.py` | 0 | 4 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 10 | `irp_file_fragment_api_report` | IRPFileFragment | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_file_fragment.py` | 4 | 4 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 11 | `irp_external_check_registry_api_report` | IRPExternalCheckRegistry | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_external_check_registry.py` | 0 | 3 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 12 | `irp_code_gen_simplifiers_registry_api_report` | IRPCodeGenSimplifiersRegistry | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_code_gen_simplifiers_registry.py` | 0 | 2 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 13 | `irp_search_result_api_report` | IRPSearchResult | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_search_result.py` | 3 | 5 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 14 | `irp_progress_bar_api_report` | IRPProgressBar | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_progress_bar.py` | 0 | 3 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 15 | `ir_pow_text_listener_api_report` | IRPowTextListener | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/ir_pow_text_listener.py` | 1 | 3 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 16 | `ir_pow_list_listener_api_report` | IRPowListListener | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/ir_pow_list_listener.py` | 1 | 3 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 17 | `irp_rhapsody_server_api_report` | IRPRhapsodyServer | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_rhapsody_server.py` | 0 | 5 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 18 | `irp_base_external_code_generator_tool_api_report` | IRPBaseExternalCodeGeneratorTool | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_base_external_code_generator_tool.py` | 0 | 3 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 19 | `irp_controlled_file_api_report` | IRPControlledFile | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_controlled_file.py` | 2 | 3 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 20 | `irp_external_roundtrip_invoker_api_report` | IRPExternalRoundtripInvoker | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_external_roundtrip_invoker.py` | 0 | 1 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 21 | `irpascii_file_api_report` | IRPASCIIFile | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_ascii_file.py` | 0 | 4 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 22 | `irp_code_generator_api_report` | IRPCodeGenerator | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_code_generator.py` | 0 | 3 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 23 | `irpax_view_ctrl_api_report` | IRPAXViewCtrl | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_ax_view_ctrl.py` | 0 | 3 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 24 | `irp_round_trip_api_report` | IRPRoundTrip | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_round_trip.py` | 0 | 2 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 25 | `irp_external_code_generator_invoker_api_report` | IRPExternalCodeGeneratorInvoker | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_external_code_generator_invoker.py` | 0 | 2 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 26 | `irp_java_plugins_api_report` | IRPJavaPlugins | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_java_plugins.py` | 0 | 1 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |
| 27 | `irp_integrator_api_report` | IRPIntegrator | `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_integrator.py` | 0 | 1 | 7/8 (①②③④⑥⑦⑧; ⑤ no live fixture) | ⬜ open |

## Row details

<details>
<summary><code>irp_search_query_api_report</code> · IRPSearchQuery · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** full sync complete; API report 0 actionable deviations; `verify_sync.py IRPSearchQuery --strict-getters` green; live Windows run 15/15 passed (`--rhapsody-hidden-ui`).
- **Note:** split out of `irp_codegen.py` into the canonical `irp_search_query.py`; 44 legacy bindings migrated to capital COM spellings / property shapes, 33 legacy-helper sites removed. `search_scope_object` is a P0 blocker (no value type accepted by COM/Java). Unit coverage 100% (171 stmts, 84 branches); full unit suite 2701 passed.
- [x] ① §1 — 56 public members inventoried; getter matrix seeded and populated.
- [x] ② §2 — canonical module, mirrored unit/integration tests, `__init__` exports and lazy mapping repointed; `irp_codegen.py` re-exports from the new module.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations; capital spellings bound where catalog lists dual variants (live surface exposes only capitals).
- [x] ④ §4 — 69 fake-COM unit tests, 100% statements/branches; full unit suite green.
- [x] ⑤ §5 — 15 integration tests with a real search manager and query; live Windows run 15/15 passed.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_search_query.md` (SWR_ELEM_00396).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_search_query.rst` (56 autodoc directives) + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; full unit suite 2701 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_file_api_report</code> · IRPFile · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** full sync complete; API report 0 actionable deviations; `verify_sync.py IRPFile --strict-getters` green; live Windows run 5/5 passed (`--rhapsody-hidden-ui`).
- **Note:** split out of `irp_files.py` into canonical `irp_file.py`; four getter/setter pairs migrated to COM property shapes, `get_path` bound to `path`. `fileType` writes fault live (binding retained); `files` has no nesting API (P0 blocker). Unit coverage 100% (40 stmts, 20 branches).
- [x] ① §1 — 14 public members inventoried; getter matrix seeded and populated.
- [x] ② §2 — canonical module, mirrored unit/integration tests, exports/importers repointed (incl. `IRPComponent.add_file`).
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations.
- [x] ④ §4 — 15 fake-COM unit tests, 100% statements/branches; full unit suite green.
- [x] ⑤ §5 — 5 integration tests with a real component file; live Windows run 5/5 passed.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_file.md` (SWR_ELEM_00397).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_file.rst` (14 autodoc directives) + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; full unit suite 2701 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_internal_oem_plugin_api_report</code> · IRPInternalOEMPlugin · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 14 unit tests at 100% coverage, `verify_sync.py --strict-getters` green) but §5 stays open: no COM or Java API obtains a plugin instance, so no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_ide.py` into canonical `irp_internal_oem_plugin.py`; thirteen lowercase bindings migrated to the catalogued capital COM spellings (`RhpPluginSetApplication` included), quoted annotation unquoted. `irp_ide.py` deleted.
- [x] ① §1 — 14-member JavaDoc inventory published in the wrapper report.
- [x] ② §2 — canonical module, mirrored unit test renamed to `test_irp_internal_oem_plugin.py`, exports/lazy mapping repointed.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations after the capital-spelling migration.
- [x] ④ §4 — 14 fake-COM unit tests, 100% statements/branches; full unit suite green.
- [ ] ⑤ §5 — no COM/Java accessor obtains an internal OEM plugin instance; no live cases.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_internal_oem_plugin.md` (SWR_ELEM_00425).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_internal_oem_plugin.rst` (14 autodoc directives) + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_selection_api_report</code> · IRPSelection · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** full sync complete; API report 0 actionable deviations; `verify_sync.py IRPSelection --strict-getters` green; live Windows run 3/3 passed (`--rhapsody-hidden-ui`).
- **Note:** split out of `irp_ide.py` into canonical `irp_selection.py`; `interface_name` property added for the JavaDoc `getInterfaceName` member. Unit coverage 100% (23 stmts, 16 branches).
- [x] ① §1 — 9 public members inventoried; getter matrix seeded and populated.
- [x] ② §2 — canonical module, mirrored unit/integration tests, exports/importers repointed.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations.
- [x] ④ §4 — 9 fake-COM unit tests, 100% statements/branches; full unit suite green.
- [x] ⑤ §5 — 3 integration tests using `IRPApplication.get_selection()`; live Windows run 3/3 passed.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_selection.md` (SWR_ELEM_00398).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_selection.rst` (9 autodoc directives) + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; full unit suite 2702 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_diag_synth_api_api_report</code> · IRPDiagSynthAPI · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 8 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_codegen.py` into canonical `irp_diag_synth_api.py`; `sDAddConditionMark`/`sendMessage` migrated to capital COM spellings, `interface_name` property added.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — `IRPApplication.getDiagSynthAPI(clientName)` faults for every probed client name; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_plug_in_window_api_report</code> · IRPPlugInWindow · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** full sync complete; API report 0 actionable deviations; `verify_sync.py IRPPlugInWindow --strict-getters` green; live Windows run 5/5 passed (`--rhapsody-hidden-ui`).
- **Note:** split out of `irp_ide.py` into canonical `irp_plug_in_window.py`; eight COM calls migrated to capital spellings, six legacy-helper sites removed, `interface_name` property added. `set_docking`/`set_pos_string` execute but do not persist (P0 blockers). Unit coverage 100% (22 stmts, 16 branches).
- [x] ① §1 — 9 public members inventoried; getter matrix seeded and populated.
- [x] ② §2 — canonical module, mirrored unit/integration tests, exports repointed.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations.
- [x] ④ §4 — 9 fake-COM unit tests, 100% statements/branches; full unit suite green.
- [x] ⑤ §5 — 5 integration tests using `IRPApplication.get_plug_in_window()`; live Windows run 5/5 passed.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_plug_in_window.md` (SWR_ELEM_00400).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_plug_in_window.rst` (9 autodoc directives) + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; full unit suite 2704 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_search_manager_api_report</code> · IRPSearchManager · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** full sync complete; API report 0 actionable deviations; `verify_sync.py IRPSearchManager --strict-getters` green; live Windows run 3/3 passed (`--rhapsody-hidden-ui`).
- **Note:** split out of `irp_codegen.py` into canonical `irp_search_manager.py` with its dispatch-cast helper; `interface_name` property added. Unit coverage 100% (26 stmts, 10 branches).
- [x] ① §1 — 5 public members inventoried; getter matrix seeded and populated.
- [x] ② §2 — canonical module, mirrored unit/integration tests, exports repointed.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations.
- [x] ④ §4 — 8 fake-COM unit tests, 100% statements/branches; full unit suite green.
- [x] ⑤ §5 — 3 integration tests using `IRPApplication.get_search_manager()`; live Windows run 3/3 passed.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_search_manager.md` (SWR_ELEM_00401).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_search_manager.rst` (5 autodoc directives) + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; full unit suite 2708 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>ir_pow_pane_mgr_api_report</code> · IRPowPaneMgr · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 5 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_ide.py` into canonical `ir_pow_pane_mgr.py`; two calls migrated to capital COM spellings, `interface_name` property added.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — `IRPApplication.getOWPaneMgr(clientID)` faults for every probed client ID; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_external_ide_registry_api_report</code> · IRPExternalIDERegistry · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 4 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_ide.py` into canonical `irp_external_ide_registry.py`; two calls migrated to capital COM spellings, `interface_name` property added.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — application accessor returns a wrapper with a null COM object; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_file_fragment_api_report</code> · IRPFileFragment · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** full sync complete; API report 0 actionable deviations; `verify_sync.py IRPFileFragment --strict-getters` green; live Windows run 3/3 passed (`--rhapsody-hidden-ui`).
- **Note:** split out of `irp_files.py` into canonical `irp_file_fragment.py`; three getter/setter pairs migrated to COM property shapes. Unit coverage 100% (17 stmts, 2 branches).
- [x] ① §1 — 4 public members inventoried; getter matrix seeded and populated.
- [x] ② §2 — canonical module, mirrored unit/integration tests, exports repointed.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations.
- [x] ④ §4 — 5 fake-COM unit tests, 100% statements/branches; full unit suite green.
- [x] ⑤ §5 — 3 integration tests with a real file fragment; live Windows run 3/3 passed.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_file_fragment.md` (SWR_ELEM_00404).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_file_fragment.rst` (4 autodoc directives) + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; full unit suite 2710 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_external_check_registry_api_report</code> · IRPExternalCheckRegistry · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** full sync complete; API report 0 actionable deviations; `verify_sync.py IRPExternalCheckRegistry --strict-getters` green; live Windows run 2/2 passed (`--rhapsody-hidden-ui`).
- **Note:** split out of `irp_codegen.py` into canonical `irp_external_check_registry.py`; `interface_name` property added. Unit coverage 100% (10 stmts, 4 branches).
- [x] ① §1 — 3 public members inventoried; getter matrix seeded and populated.
- [x] ② §2 — canonical module, mirrored unit/integration tests, exports repointed.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations.
- [x] ④ §4 — 3 fake-COM unit tests, 100% statements/branches; full unit suite green.
- [x] ⑤ §5 — 2 integration tests using `IRPApplication.get_external_checker_registry()`; live Windows run 2/2 passed.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_external_check_registry.md` (SWR_ELEM_00405).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_external_check_registry.rst` (3 autodoc directives) + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; full unit suite 2711 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_code_gen_simplifiers_registry_api_report</code> · IRPCodeGenSimplifiersRegistry · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** full sync complete; API report 0 actionable deviations; `verify_sync.py IRPCodeGenSimplifiersRegistry --strict-getters` green; live Windows run 2/2 passed (`--rhapsody-hidden-ui`).
- **Note:** split out of `irp_codegen.py` into canonical `irp_code_gen_simplifiers_registry.py`; `interface_name` property added. Unit coverage 100% (8 stmts, 2 branches).
- [x] ① §1 — 2 public members inventoried; getter matrix seeded and populated.
- [x] ② §2 — canonical module, mirrored unit/integration tests, exports repointed.
- [x] ③ §3 — report regenerated from authority: 0 actionable deviations.
- [x] ④ §4 — 2 fake-COM unit tests, 100% statements/branches; full unit suite green.
- [x] ⑤ §5 — 2 integration tests using `IRPApplication.get_code_gen_simplifiers_registry()`; live Windows run 2/2 passed.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_code_gen_simplifiers_registry.md` (SWR_ELEM_00406).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_code_gen_simplifiers_registry.rst` (2 autodoc directives) + toctree entry.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; full unit suite 2712 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_search_result_api_report</code> · IRPSearchResult · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 5 unit tests at 100% coverage, verify_sync green) but §5 stays open: no reliable live result fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_codegen.py` into canonical `irp_search_result.py`; four getters migrated to COM property shapes, `interface_name` property added.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — search returns no results for freshly created elements; no live accessor cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_progress_bar_api_report</code> · IRPProgressBar · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 3 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_ide.py` into canonical `irp_progress_bar.py`; `interface_name` property added and `tick` documented as an alias for JavaDoc `getTick`. 11 JavaDoc-only properties are expected differences.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — `IRPProject.getNewProgressBar()` faults with COM `E_FAIL`; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>ir_pow_text_listener_api_report</code> · IRPowTextListener · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 3 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_ide.py` into canonical `ir_pow_text_listener.py`; two calls migrated to capital COM spellings, `interface_name` property added, legacy helper removed.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — pane manager accessor faults; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>ir_pow_list_listener_api_report</code> · IRPowListListener · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 3 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_ide.py` into canonical `ir_pow_list_listener.py`; two calls migrated to capital COM spellings, `interface_name` property added, legacy helper removed.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — pane manager accessor faults; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_rhapsody_server_api_report</code> · IRPRhapsodyServer · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 5 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_codegen.py` into canonical `irp_rhapsody_server.py`; `interface_name` property added and missing `RhapsodyApplication` import restored.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — no COM/Java accessor obtains a server instance; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_base_external_code_generator_tool_api_report</code> · IRPBaseExternalCodeGeneratorTool · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 3 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_codegen.py` into canonical `irp_base_external_code_generator_tool.py`; subclass imports repointed. No binding changes needed (0 deviations).
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — abstract base has no registered live tool; no cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_controlled_file_api_report</code> · IRPControlledFile · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 3 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_files.py` into canonical `irp_controlled_file.py`; full-path accessor migrated to COM property shape, legacy helper removed.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — no COM/Java accessor obtains a controlled file; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_external_roundtrip_invoker_api_report</code> · IRPExternalRoundtripInvoker · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 1 unit test at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_codegen.py` into canonical `irp_external_roundtrip_invoker.py`; `interface_name` property added.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — no COM/Java accessor obtains an invoker instance; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irpascii_file_api_report</code> · IRPASCIIFile · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 4 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_files.py` into canonical `irp_ascii_file.py`; `interface_name` property added. Empty aggregate module `irp_files.py` deleted.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — no COM/Java accessor obtains an ASCII file; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_code_generator_api_report</code> · IRPCodeGenerator · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 3 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_codegen.py` into canonical `irp_code_generator.py`; `interface_name` property added and quoted annotations unquoted (clearing two signature-type false positives).
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — no COM/Java accessor obtains a code generator; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irpax_view_ctrl_api_report</code> · IRPAXViewCtrl · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 3 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_ide.py` into canonical `irp_ax_view_ctrl.py`; two calls migrated to capital COM spellings, `interface_name` property added, dependent imports repointed.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — no COM/Java accessor obtains a view controller; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_round_trip_api_report</code> · IRPRoundTrip · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 2 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_codegen.py` into canonical `irp_round_trip.py`; `interface_name` property added and invoker subclass split into its own module.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — no COM/Java accessor obtains a round-trip instance; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_external_code_generator_invoker_api_report</code> · IRPExternalCodeGeneratorInvoker · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 2 unit tests at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split out of `irp_codegen.py` into canonical `irp_external_code_generator_invoker.py`; `interface_name` property added.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — abstract invoker is not registered on this build; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_java_plugins_api_report</code> · IRPJavaPlugins · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 1 unit test at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split into canonical module with `interface_name` property added.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — no COM/Java accessor obtains an instance; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_integrator_api_report</code> · IRPIntegrator · 7/8 steps · ⬜ open</summary>

- **Status (2026-11-30):** API sync complete (0 actionable deviations, 1 unit test at 100% coverage, verify_sync green) but §5 stays open: no live fixture exists. P0 blocker recorded in `index.md`.
- **Note:** split into canonical module with `interface_name` property added.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — no COM/Java accessor obtains an instance; no live cases.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>
