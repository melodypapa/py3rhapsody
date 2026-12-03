# Sync todo — `templates`

**3 classes** · ✅ 2 archived · ⚠️ 1 complete with deviation · ⬜ 0 open

One row per sync run. A step is ticked only when its evidence lands; a row is archived only after all eight steps pass. Binding rule: one pywin32-exposed COM member per call — `call_com(lambda: self._com.Name(...))` for methods, `get_com_property` / `set_com_property` for properties; catalog-absent sites are blockers, never blind migrations. Canonical package: `src/rhapsody_cli/models/com/telelogic/rhapsody/core/`, mirrored tests under `tests/{unit,integration}/models/com/telelogic/rhapsody/core/`.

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

`[x] §2` on every row records the 2026-11-24 bulk package move; the 2026-11-30 runs completed the move by splitting the legacy combined `irp_templates.py` into one canonical module per Java interface.

## At a glance

| # | Class | Interface | Legacy source | Sites | Owned | Steps | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `irp_template_instantiation` | IRPTemplateInstantiation | `rhapsody_cli/models/elements/templates/model_templates.py` | 1 | 1 | 8/8 | ✅ archived |
| 2 | `irp_template_parameter` | IRPTemplateParameter | `rhapsody_cli/models/elements/templates/model_templates.py` | 4 | 5 | 8/8 | ⚠️ complete with deviation |
| 3 | `irp_template_instantiation_parameter` | IRPTemplateInstantiationParameter | `rhapsody_cli/models/elements/templates/model_templates.py` | 4 | 4 | 8/8 | ✅ archived |

## Row details

<details>
<summary><code>irp_template_instantiation</code> · IRPTemplateInstantiation · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** synced. Canonical module `irp_template_instantiation.py`; 1 owned member bound as the pywin32 property `templateInstantiationParameters` via `get_com_property`.
- **Evidence:** validator clean (0 deviations); `verify_sync.py` clean incl. `--strict-getters`; unit 2 passed / 100% (8 stmts, 0 branches); live integration 1 passed; full unit suite 2728 passed.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_template_parameter</code> · IRPTemplateParameter · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** API synced; one live member limitation recorded. Canonical module `irp_template_parameter.py`; `parameterKind` and `representative` bound as pywin32 properties, `setClassType` as a zero-arg method; `_PYWIN_INTERFACE` added for the `addNewAggr` generic dispatch.
- **Blocker:** assigning `parameter_kind` through the exact `parameterKind` COM property is accepted by pywin32 but leaves the value unchanged on this Rhapsody build (probed 2026-11-30 with class, type, value, instance, Class, Type, Value, model). Binding retained per §4; unit setter covered; getter live-verified via `setClassType()`.
- **Evidence:** validator clean (0 deviations); `verify_sync.py` clean incl. `--strict-getters`; unit 6 passed / 100% (20 stmts, 2 branches); live integration 3 passed; full unit suite 2728 passed.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_template_instantiation_parameter</code> · IRPTemplateInstantiationParameter · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** synced. Canonical module `irp_template_instantiation_parameter.py`; `argValue` and `type` bound as pywin32 properties with read/write Python properties; `_PYWIN_INTERFACE` added for collection dispatches.
- **Evidence:** validator clean (0 deviations); `verify_sync.py` clean incl. `--strict-getters`; unit 6 passed / 100% (19 stmts, 0 branches); live integration 2 passed; full unit suite 2728 passed.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>
